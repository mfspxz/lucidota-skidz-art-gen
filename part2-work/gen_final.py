#!/usr/bin/env python3
"""Stage 6a — last gap (aura ring) + palette verification of every part-2 PNG +
verification.json extension (append, never replace)."""
import json, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from core import *
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
REG = []
def ring(size, colours):
    grid = []
    c = (size - 1) / 2
    for y in range(size):
        row = ''
        for x in range(size):
            d = math.sqrt((x - c) ** 2 + (y - c) ** 2)
            ch = '.'
            for rad, cc in colours:
                if abs(d - rad) < 0.9: ch = cc
            row += ch
        grid.append(row)
    return grid
save_sprite('fx/aura_ring', ring(16, [(7, 'k'), (5, 'W')]), {'k': HEX['pink'], 'W': HEX['paper']}, 4, REG)
json.dump(REG, open(os.path.join(HERE, 'stage6.json'), 'w'), indent=1)

# ---- gather all part-2 registries ----
entries = []
for fn in ('stage1.json', 'stage2.json', 'stage3.json', 'stage4.json', 'stage5a.json', 'stage5b.json', 'stage6.json'):
    entries += json.load(open(os.path.join(HERE, fn)))
# dedupe by file (pigpen_mud was re-rendered once)
by_file = {}
for e in entries:
    by_file[e['file']] = e
entries = sorted(by_file.values(), key=lambda e: e['name'])
print('part2 unique files:', len(entries))

new_records = []
bad = []
for e in entries:
    im = Image.open(e['file']).convert('RGBA')
    px = im.load()
    off = 0
    off_cols = {}
    for y in range(im.size[1]):
        for x in range(im.size[0]):
            r, g, b, a = px[x, y]
            if a == 0: continue
            h = '%02x%02x%02x' % (r, g, b)
            if h not in CANON:
                off += 1
                off_cols[h] = off_cols.get(h, 0) + 1
    rec = {'name': e['name'], 'file': e['file'], 'w': im.size[0], 'h': im.size[1],
           'figma': 'local-render', 'source': 'part2-construction',
           'actual_size': [im.size[0], im.size[1]], 'off_palette_px': off,
           'off_palette_colours': off_cols,
           'palette': 'PASS' if off == 0 else 'FAIL',
           'size_ok': (im.size[0] == e['w'] and im.size[1] == e['h'])}
    new_records.append(rec)
    if off: bad.append((e['name'], off, off_cols))
print('palette FAILs:', len(bad))
for b in bad[:20]: print(' ', b)

vpath = os.path.join(os.path.dirname(HERE), 'verification.json')
ver = json.load(open(vpath))
existing = {r['file'] for r in ver}
add = [r for r in new_records if r['file'] not in existing]
ver += add
json.dump(ver, open(vpath, 'w'), indent=1)
print('verification.json now:', len(ver), 'entries (+%d)' % len(add))
json.dump(new_records, open(os.path.join(HERE, 'part2_records.json'), 'w'), indent=1)
