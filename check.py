"""Independent release checks, including all records and sensitivity tests. Standard library."""
import csv
import hashlib
import json
import math
import struct
import xml.etree.ElementTree as ET
from collections import Counter
from datetime import date, timedelta, datetime, timezone
from decimal import Decimal
from pathlib import Path

from read_pixel import record

ROOT = Path(__file__).resolve().parent
SRC,OUT,DOC = ROOT/'src', ROOT/'public', ROOT/'docs'
KEYS = ('sau','susqueda')
N = 480*320


def read(file):
    with file.open(encoding='utf-8',newline='') as stream:
        return list(csv.DictReader(stream))


def decoded(file):
    output = bytearray()
    value,unit = 0,1
    for b in file.read_bytes():
        value += (b%128)*unit
        if b<128:
            count,which = divmod(value,4)
            assert count>0 and which<=2
            output.extend(bytes([which])*count)
            value,unit = 0,1
        else:
            unit *= 128
    assert unit==1 and len(output)==36*N
    return output


def winner(a,b):
    return 'tie' if a==b else 'sau' if a>b else 'susqueda'


def verify_inputs():
    for line in (ROOT/'INPUTS.sha256').read_text().splitlines():
        signature,name = line.split('  ')
        assert hashlib.sha256((ROOT/name).read_bytes()).hexdigest()==signature
    metadata = json.loads((SRC/'aca.json').read_text())
    stamp = datetime.fromtimestamp(metadata['rowsUpdatedAt'],timezone.utc)
    assert stamp.strftime('%Y-%m-%dT%H:%M:%SZ')==metadata['updated_utc']
    sites = read(SRC/'windows.csv')
    assert [r['id'] for r in sites]==list(KEYS)
    for r,(lat,lon) in zip(sites,[(41.968624956,2.413554059),(41.979075237,2.527357457)]):
        assert float(r['south'])<lat<float(r['north'])
        assert float(r['west'])<lon<float(r['east'])
        assert int(r['column'])==round(4000*float(r['west']))
        assert int(r['row'])==round(4000*(50-float(r['north'])))
        assert int(r['width'])==480 and int(r['height'])==320
    raw = read(SRC/'aca.csv')
    assert len(raw)==2192
    readings = {}
    for r in raw:
        key = {'Embassament de Sau (Vilanova de Sau)':'sau',
               'Embassament de Susqueda (Osor)':'susqueda'}[r['estaci']]
        day = r['dia'].split('T')[0]
        assert key not in readings.setdefault(day,{})
        readings[day][key] = Decimal(r['volum_embassat']), Decimal(r['percentatge_volum_embassat'])
    assert sorted(readings)==[(date(2022,1,1)+timedelta(days=i)).isoformat() for i in range(1096)]
    rasters = {k:decoded(SRC/(k+'.rle')) for k in KEYS}
    for k,r,c in [('sau',102,161),('susqueda',102,366)]:
        series = record(k,r,c)[2]
        assert series==list(rasters[k][r*480+c::N])
        assert series.count(2)==15
    return readings,rasters


CARDINAL = ((-1,0),(1,0),(0,-1),(0,1))
FULL = CARDINAL + ((-1,-1),(-1,1),(1,-1),(1,1))


def adjacent(pt,directions=CARDINAL):
    r,c = pt
    return {(r+i,c+j) for i,j in directions if 0<=r+i<320 and 0<=c+j<480}


def largest(points,directions):
    remaining = points.copy()
    best = 0
    while remaining:
        frontier = [remaining.pop()]
        total = 0
        while frontier:
            total += 1
            active = adjacent(frontier.pop(),directions)&remaining
            frontier.extend(active)
            remaining -= active
        best = max(best,total)
    return best


def stress(frame,north):
    points = {divmod(pos,480) for pos,v in enumerate(frame) if v==2}
    tests = dict(full=len(points),largest4=largest(points,CARDINAL),largest8=largest(points,FULL))
    for size in (10,20,30):
        tests['crop'+str(size)] = sum(size<=r<320-size and size<=c<480-size for r,c in points)
    grow = shrink = points
    for size in (1,2):
        grow = grow.union(*(adjacent(p) for p in grow))
        shrink = {p for p in shrink if len(adjacent(p)&shrink)==4}
        tests['dilate'+str(size)] = len(grow)
        tests['erode'+str(size)] = len(shrink)
    tests['cos_latitude'] = round(math.fsum(math.cos(math.radians(north-(r+.5)/4000)) for r,c in points),6)
    return tests


def near(a,b):
    assert abs(Decimal(a)-b)<=Decimal('0.000000501'),(a,b)


def verify_tables():
    readings,rasters=verify_inputs()
    tiles=read(SRC/'tiles.csv')
    months=read(OUT/'months.csv')
    daily=read(OUT/'daily.csv')
    variants=read(DOC/'checks.csv')
    assert [len(a) for a in (tiles,months,daily,variants)]==[36,36,1096,66]
    assert [q['date'] for q in daily]==sorted(readings)
    by_day={r['date']:r for r in daily}
    for r in daily+months+variants:
        assert 'Generalitat de Catalunya.' in r['aca_source'] and r['aca_updated']=='2026-12-28'
        assert 'gn9e-3qhr' in r['aca_source'] and 'EC JRC/Google' in r['map_source']
    modes={(q['month'],q['test']):q for q in variants}
    assert len(modes)==66
    july_extremes=[]
    for i,(tile,m) in enumerate(zip(tiles,months)):
        month=f'{2022+i//12}-{i%12+1:02}'
        assert tile['month']==m['month']==month and int(m['cells_per_window'])==N
        dates=[d for d in sorted(readings) if d.startswith(month)]
        assert int(m['days'])==len(dates)
        frames={k:a[N*i:N*(i+1)] for k,a in rasters.items()}
        possible,means={},{}
        for k,a in frames.items():
            assert hashlib.sha256(a).hexdigest()==tile[k+'_sha256']
            counts=Counter(a)
            for field,v in [('water',counts[2]),('missing',counts[0]),('upper',N-counts[1]),('observed',N-counts[0])]:
                assert int(m[k+'_'+field])==v
            possible[k]=(counts[2],N-counts[1])
            means[k]=sum(readings[d][k][0] for d in dates)/len(dates)
            near(m[k+'_mean_hm3'],means[k])
        assert m['mean_storage_leader']==winner(*means.values())
        ranks={winner(a,b) for a in possible['sau'] for b in possible['susqueda']}
        ahead=next(iter(ranks)) if len(ranks)==1 else 'unknown'
        full=all(0 not in a for a in frames.values())
        state='complete' if full else 'uncertain' if ahead=='unknown' else 'bounded'
        assert ahead==m['monthly_map_leader'] and state==m['coverage']
        if full:
            a,b=[stress(frames[k],n) for k,n in zip(KEYS,[42.030,42.015])]
            for name,x in a.items():
                t=modes[month,name]
                assert float(t['sau'])==x and float(t['susqueda'])==b[name]
                assert winner(x,b[name])==t['monthly_map_leader']
                if month.endswith('-07'):
                    assert x>b[name]
        if month.endswith('-07'):
            july_extremes.append(min(readings[d]['susqueda'][0] for d in dates)-max(readings[d]['sau'][0] for d in dates))
        outcomes=Counter()
        gaps=[]
        for d in dates:
            q=by_day[d]
            assert q['month']==month and q['coverage']==state
            (v1,p1),(v2,p2)=(readings[d][k] for k in KEYS)
            assert winner(v1,v2)==q['daily_storage_leader']=='susqueda'
            assert winner(p1,p2)==q['percentage_leader']
            assert p1-p2==Decimal(q['sau_minus_susqueda_pp'])
            assert v2-v1==Decimal(q['susqueda_minus_sau_hm3'])
            assert q['monthly_map_leader']==ahead
            gaps.append(v2-v1)
            expected={'unknown':'unknown','sau':'different','susqueda':'same'}[ahead]
            outcomes[expected]+=1
            assert q['comparison']==expected
        assert min(gaps)==Decimal(m['minimum_gap_hm3']) and max(gaps)==Decimal(m['maximum_gap_hm3'])
        for field in ('unknown','different','same'):
            assert int(m[field+'_days'])==outcomes[field]
    assert Counter(m['monthly_map_leader'] for m in months)==dict(unknown=16,sau=9,susqueda=11)
    assert Counter(m['coverage'] for m in months)==dict(uncertain=16,bounded=14,complete=6)
    assert sum(int(m['sau_observed'])+int(m['susqueda_observed'])==0 for m in months)==10
    assert Counter(q['comparison'] for q in daily)==dict(unknown=484,different=275,same=337)
    assert Counter(q['comparison'] for q in daily if q['coverage']=='complete')==dict(different=154,same=31)
    assert Counter(q['percentage_leader'] for q in daily)==dict(sau=126,susqueda=969,tie=1)
    assert min((Decimal(r['susqueda_minus_sau_hm3']),r['date']) for r in daily)==(Decimal('1.75'),'2024-06-21')
    assert july_extremes==list(map(Decimal,['25.88','13.45','13.35']))
    assert {m['month'][5:] for m in months if m['coverage']=='complete' and sum(
        o['month'][5:]==m['month'][5:] and o['coverage']=='complete' for o in months)==3}=={'07'}
    print('All 11,059,200 labels verified. All 36 months, 1,096 dates and 66 alternative calculations agree.')


def check_publication():
    html=(OUT/'index.html').read_text()
    assert html.count('<style>')==html.count('User-Agent header.')==1
    assert (ROOT/'story.json').read_bytes()==(OUT/'story.json').read_bytes()
    assert '#reuse' in html and 'gn9e-3qhr' in html
    for folder in (OUT,DOC/'ca',DOC/'es'):
        for name in ('main','calendar'):
            ET.parse(folder/(name+'.svg'))
            svg=(folder/(name+'.svg')).read_text()
            assert 'gn9e-3qhr' in svg and 'EC JRC/Google' in svg
            png=(folder/(name+'.png')).read_bytes()
            assert struct.unpack('>II',png[16:24])==(2400,2400)
    print('All six SVGs parse, all six PNGs measure 2,400 × 2,400.')


if __name__=='__main__':
    verify_tables()
    check_publication()
