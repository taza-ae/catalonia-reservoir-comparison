"""Print all 36 satellite labels at a chosen local pixel. Standard library only."""
import argparse
import calendar
import csv
from pathlib import Path

SRC = Path(__file__).resolve().parent / 'src'


def record(window, row, column):
    with (SRC/'windows.csv').open(newline='', encoding='utf-8') as stream:
        sites = {r['id']:r for r in csv.DictReader(stream)}
    if window not in sites or not 0 <= row < 320 or not 0 <= column < 480:
        raise ValueError('Choose sau or susqueda, row 0 to 319, column 0 to 479.')
    meta = sites[window]
    lat = float(meta['north']) - (row + .5) / 4000
    lon = float(meta['west']) + (column + .5) / 4000
    cursor = value = shift = 0
    history = []
    target = row * 480 + column
    for b in (SRC/(window+'.rle')).read_bytes():
        value |= (b & 127) << shift
        if b >= 128:
            shift += 7
            continue
        run, label = divmod(value, 4)
        if cursor <= target < cursor + run:
            history.append(label)
            target += 153600
        cursor += run
        value = shift = 0
    assert len(history) == 36
    return lat, lon, history


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('window', choices=('sau', 'susqueda'))
    parser.add_argument('row', type=int)
    parser.add_argument('column', type=int)
    args = parser.parse_args()
    latitude, longitude, series = record(args.window, args.row, args.column)
    print(f'{args.window} row {args.row} column {args.column} · centre {latitude:.6f}, {longitude:.6f}')
    print('Year ' + ' '.join(calendar.month_abbr[1:]))
    for i in range(3):
        print(2022+i, ' '.join(f' {".OW"[n]} ' for n in series[12*i:12*i+12]))
    print('W water · O observed without water label · . no observation')
