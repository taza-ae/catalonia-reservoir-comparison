"""Reproduce 72 raster windows. Read local TIFFs or just two blocks per month online."""
import argparse
import csv
import hashlib
from pathlib import Path
import struct
import urllib.request
from concurrent.futures import ThreadPoolExecutor

import numpy as np
import rasterio
from rasterio.io import MemoryFile
from rasterio.windows import Window

SRC = Path(__file__).resolve().parent / 'src'


def digest(data):
    return hashlib.sha256(data).hexdigest()


def table(name):
    with (SRC/name).open(encoding='utf-8',newline='') as f:
        return list(csv.DictReader(f))


def byte_range(url,lo,hi):
    request = urllib.request.Request(url,headers={'Range':f'bytes={lo}-{hi}'})
    with urllib.request.urlopen(request,timeout=45) as response:
        if response.status!=206 or not response.headers['Content-Range'].startswith(f'bytes {lo}-{hi}/'):
            raise RuntimeError('Server did not return the requested byte range')
        buf = response.read()
    assert len(buf)==hi-lo+1
    return buf


def web_ranges(url):
    """The pinned files are little-endian BigTIFFs with a 40 by 40 tile directory."""
    if not url.startswith('https://s3.waw4-1.cloudferro.com/swift/v1/global-surface-water/download2024/'):
        raise ValueError('Unexpected archive URL')
    header = byte_range(url,0,32767)
    get = lambda fmt,pos:struct.unpack_from('<'+fmt,header,pos)
    assert header[:4]==b'II+\x00'
    base = get('Q',8)[0]
    tags = {code:(kind,count,point) for code,kind,count,point in
            (get('HHQQ',base+8+20*i) for i in range(get('Q',base)[0]))}
    assert tags[322][2]==tags[323][2]==1024
    seq = lambda tag:get(str(tags[tag][1])+{16:'Q',4:'I'}[tags[tag][0]],tags[tag][2])
    offsets,counts = seq(324),seq(325)
    # Both requested windows fall entirely inside tile row 31, columns 8 and 9.
    start = offsets[31*40+8]-4
    end = offsets[31*40+9]+counts[31*40+9]+3
    assert 32768<=start<end<200000000
    body = byte_range(url,start,end)
    return header,start,body


def windows(tile):
    assert tile.shape==(40000,40000) and tile.crs.to_epsg()==4326
    assert np.allclose(tile.bounds,(0,40,10,50),rtol=0,atol=1e-9)
    for row in table('windows.csv'):
        w = Window(*(int(row[k]) for k in ('column','row','width','height')))
        bounds = tuple(float(row[k]) for k in ('west','south','east','north'))
        assert np.allclose(tile.window_bounds(w),bounds,rtol=0,atol=1e-9)
        arr = tile.read(1,window=w)
        assert arr.shape==(320,480) and arr.dtype==np.uint8 and arr.max()<=2
        yield row['id'],arr


def extract(row,folder):
    if folder is None:
        header,start,body = web_ranges(row['url'])
        with MemoryFile() as mem:
            mem.write(header)
            mem.seek(start)
            mem.write(body)
            with mem.open() as img:
                pair = dict(windows(img))
    else:
        with rasterio.open(folder/row['url'].split('/')[-1]) as img:
            pair = dict(windows(img))
    for key,arr in pair.items():
        assert digest(arr.tobytes())==row[key+'_sha256'],row['month']
    return pair


def encode(a):
    """Each unsigned LEB128 integer encodes (run length * 4 + class)."""
    flat = a.ravel()
    offsets = np.r_[0, 1 + np.flatnonzero(flat[1:] != flat[:-1]), len(flat)]
    codes = np.diff(offsets) * 4 + flat[offsets[:-1]]
    encoded = bytearray()
    for n in codes.tolist():
        while n > 127:
            encoded.append((n & 127) | 128)
            n >>= 7
        encoded.append(n)
    return bytes(encoded)


if __name__=='__main__':
    p = argparse.ArgumentParser(description=__doc__)
    mode = p.add_mutually_exclusive_group(required=True)
    mode.add_argument('--web',action='store_true')
    mode.add_argument('--tiles',type=Path)
    p.add_argument('destination',type=Path)
    args = p.parse_args()
    args.destination.mkdir(exist_ok=True,parents=True)
    with ThreadPoolExecutor(max_workers=2) as pool:
        results = list(pool.map(lambda r:extract(r,args.tiles),table('tiles.csv')))
    assert len(results)==36
    for site in ('sau','susqueda'):
        encoded = b''.join(encode(pair[site]) for pair in results)
        assert encoded==(SRC/(site+'.rle')).read_bytes()
        (args.destination/(site+'.rle')).write_bytes(encoded)
        print(site,len(results),digest(encoded))
