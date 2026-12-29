"""Compare fixed-window monthly water labels with daily reservoir storage rankings."""
from datetime import date, timedelta
from decimal import Decimal
from pathlib import Path
import csv
import hashlib
import json
import numpy as np
from scipy.ndimage import binary_erosion, binary_dilation, label

ROOT = Path(__file__).resolve().parent
SRC, OUT, DOC = ROOT/'src', ROOT/'public', ROOT/'docs'
KEYS = ('sau','susqueda')
STATIONS = ('Embassament de Sau (Vilanova de Sau)','Embassament de Susqueda (Osor)')
MONTHS = [f'{y}-{m:02}' for y in range(2022,2025) for m in range(1,13)]
N = 480*320
ACA = json.loads((SRC/'aca.json').read_text())
CREDIT = {'aca_source':ACA['source']+' gn9e-3qhr','aca_updated':ACA['updated_utc'][:10],
          'aca_terms':ACA['terms'],'map_source':'EC JRC/Google. Global Surface Water 1.5. Landsat imagery courtesy of the U.S. Geological Survey. Contains modified Copernicus data (2022–2024).'}


def read(path):
    with path.open(newline='', encoding='utf-8') as f:
        return list(csv.DictReader(f))


def write(path, rows):
    with path.open('w', newline='', encoding='utf-8') as f:
        out = csv.DictWriter(f, list(rows[0]), lineterminator='\n')
        out.writeheader()
        out.writerows(rows)


def decode(blob):
    runs = []
    n = shift = 0
    for b in blob:
        n |= (b & 127) << shift
        if b < 128:
            assert (n & 3) < 3 and n >= 4
            runs.append(n)
            n = shift = 0
        else:
            shift += 7
    assert not shift
    codes = np.array(runs)
    return np.repeat((codes % 4).astype('u1'), codes // 4).reshape(36, 320, 480)


def source():
    for line in (ROOT/'INPUTS.sha256').read_text().splitlines():
        expected,name = line.split('  ')
        assert hashlib.sha256((ROOT/name).read_bytes()).hexdigest()==expected,name
    maps = {k:decode((SRC/(k+'.rle')).read_bytes()) for k in KEYS}
    manifest = read(SRC/'tiles.csv')
    assert [r['month'] for r in manifest]==MONTHS
    for i,row in enumerate(manifest):
        for k in KEYS:
            assert hashlib.sha256(maps[k][i].tobytes()).hexdigest()==row[k+'_sha256']
    # The provider reports volumes to hundredths of a cubic hectometre.
    records,percent = {},{}
    for r in read(SRC/'aca.csv'):
        d = r['dia'][:10]
        key = KEYS[STATIONS.index(r['estaci'])]
        v = Decimal(r['volum_embassat'])*100
        assert v==int(v) and v>=0 and key not in records.get(d,{})
        records.setdefault(d,{})[key] = int(v)
        q = Decimal(r['percentatge_volum_embassat'])*10
        assert q==int(q)
        percent.setdefault(d,{})[key] = int(q)
    assert sorted(records)==[(date(2022,1,1)+timedelta(days=i)).isoformat() for i in range(1096)]
    assert all(set(r)==set(KEYS) for r in records.values())
    return maps,records,percent


def leader(a,b):
    return 'sau' if a>b else 'susqueda' if a<b else 'tie'


def classify(a,b,x,y):
    # No assumed class for unknown locations. Require strict separation.
    if a>b+y:
        return 'sau'
    if b>a+x:
        return 'susqueda'
    return 'tie' if a==b and x+y==0 else 'unknown'


def compare(month,frames,days):
    water = [int((a==2).sum()) for a in frames]
    missing = [int((a==0).sum()) for a in frames]
    ahead = classify(*water,*missing)
    state = 'complete' if sum(missing)==0 else 'uncertain' if ahead=='unknown' else 'bounded'
    drows,values = [],[]
    for d,pair in days:
        a,b = (pair[k] for k in KEYS)
        values.append((a,b))
        higher = leader(a,b)
        outcome = 'unknown' if ahead=='unknown' else 'same' if ahead==higher else 'different'
        drows.append(dict(date=d,month=month,coverage=state,monthly_map_leader=ahead,
                          daily_storage_leader=higher,susqueda_minus_sau_hm3=(b-a)/100,
                          comparison=outcome))
    summary = dict(month=month,coverage=state,cells_per_window=N)
    for i,key in enumerate(KEYS):
        missing_count = missing[i]
        summary[key+'_observed'] = N-missing_count
        summary[key+'_missing'] = missing_count
        summary[key+'_water'] = water[i]
        summary[key+'_upper'] = water[i]+missing_count
        summary[key+'_mean_hm3'] = round(sum(x[i] for x in values)/len(days)/100,6)
    summary.update(monthly_map_leader=ahead,mean_storage_leader=leader(*(sum(c) for c in zip(*values))),
                   days=len(days),minimum_gap_hm3=min(b-a for a,b in values)/100,
                   maximum_gap_hm3=max(b-a for a,b in values)/100)
    for category in ('same','different','unknown'):
        summary[category+'_days'] = sum(r['comparison']==category for r in drows)
    return summary,drows


def stress(month,frames):
    a,b = [x==2 for x in frames]
    def main(mask,nb):
        cc,n = label(mask,np.ones((3,3)) if nb==8 else None)
        return int(np.bincount(cc.ravel())[1:].max()) if n else 0
    def weighted(mask,north):
        lat = north-(np.arange(len(mask))+.5)/4000
        return round(float(np.dot(mask.sum(1),np.cos(np.radians(lat)))),6)
    funcs = [
        ('full',lambda m,n:int(m.sum())),
        ('largest4',lambda m,n:main(m,4)),('largest8',lambda m,n:main(m,8)),
        ('crop10',lambda m,n:int(m[10:-10,10:-10].sum())),
        ('crop20',lambda m,n:int(m[20:-20,20:-20].sum())),
        ('crop30',lambda m,n:int(m[30:-30,30:-30].sum())),
        ('erode1',lambda m,n:int(binary_erosion(m).sum())),
        ('erode2',lambda m,n:int(binary_erosion(m,iterations=2).sum())),
        ('dilate1',lambda m,n:int(binary_dilation(m).sum())),
        ('dilate2',lambda m,n:int(binary_dilation(m,iterations=2).sum())),
        ('cos_latitude',weighted)]
    for name,fn in funcs:
        s,t = fn(a,42.030),fn(b,42.015)
        yield dict(month=month,test=name,sau=s,susqueda=t,monthly_map_leader=leader(s,t))


def run():
    maps,records,percent = source()
    monthly,daily,tests = [],[],[]
    for i,m in enumerate(MONTHS):
        frames = [maps[k][i] for k in KEYS]
        summary,rows = compare(m,frames,[(d,records[d]) for d in sorted(records) if d.startswith(m)])
        monthly.append(summary)
        for d in rows:
            a,b = (percent[d['date']][k] for k in KEYS)
            d.update(percentage_leader=leader(a,b),sau_minus_susqueda_pp=(a-b)/10)
        daily.extend(rows)
        if summary['coverage']=='complete':
            tests.extend(stress(m,frames))
    for folder in [OUT,DOC]:
        folder.mkdir(exist_ok=True)
    for path,results in [(OUT/'months.csv',monthly),(OUT/'daily.csv',daily),(DOC/'checks.csv',tests)]:
        write(path,[{**row,**CREDIT} for row in results])
    return maps,records,monthly,daily,tests


if __name__=='__main__':
    from collections import Counter
    _,_,monthly,daily,tests = run()
    print(Counter((r['coverage'],r['monthly_map_leader']) for r in monthly))
    print(Counter((r['coverage'],r['comparison']) for r in daily))
    print(Counter((r['month'],r['monthly_map_leader']) for r in tests))
