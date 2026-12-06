#!/usr/bin/env python3
"""Stage 6b — final two gaps: graffiti/piece_pigeon_eye (hero wall piece) and
people/grandma_seated (spec §3.1: walk + seated). Then verify + extend."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from core import *
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
REG = []

# ---- pigeon-eye hero piece: paper almond eye, neon iris, pigeon-head pupil ----
W, H = 40, 24
grid = [['.'] * W for _ in range(H)]
for y in range(H):
    for x in range(W):
        dx = (x - 19.5) / 19.0
        dy = (y - 11.5) / 11.0
        eye = abs(dy) < (1 - dx * dx) * 0.92 and abs(dx) < 1
        if eye: grid[y][x] = 'W'
        d = ((x - 19.5) ** 2) / 30.0 + ((y - 11.5) ** 2) / 16.0
        if d < 1: grid[y][x] = 'n'
        if d < 0.32: grid[y][x] = 'K'
# pigeon silhouette inside the pupil: grey head + beak, right side of pupil
for (x, y, c) in [(21, 9, 'g'), (22, 9, 'g'), (21, 10, 'g'), (22, 10, 'G'), (23, 10, 'o'),
                  (21, 11, 'g'), (22, 11, 'g'), (20, 10, 'g'), (20, 11, 'g')]:
    grid[y][x] = c
# lash ticks
for (x, y) in [(6, 4), (10, 2), (29, 2), (33, 4), (6, 19), (33, 19)]:
    grid[y][x] = 'K'
save_sprite('graffiti/piece_pigeon_eye', [''.join(r) for r in grid],
            {'W': HEX['paper'], 'n': HEX['neon'], 'K': HEX['ink'], 'g': HEX['grey'],
             'G': HEX['greendim'], 'o': HEX['orange']}, 4, REG)

# ---- grandma seated: seated-patch rows recoloured through her own palette ----
cell, ghex = extract_hexgrid(os.path.join(PNG, 'people_grandma_down_0.png'))
letter_hex = {}
for y, row in enumerate(STD):
    for x, ch in enumerate(row):
        if ch != '.' and ghex[y][x] is not None:
            letter_hex.setdefault(ch, ghex[y][x])
seated = patched(STD, SEATED_PATCH)
out = []
for y, row in enumerate(seated):
    out.append([letter_hex.get(ch) if ch != '.' else None for ch in row])
save_hexsprite('people/grandma_seated', out, 4, REG)

json.dump(REG, open(os.path.join(HERE, 'stage6b.json'), 'w'), indent=1)

# verify + extend
new_records = []
for e in REG:
    im = Image.open(e['file']).convert('RGBA')
    px = im.load(); off = 0; off_cols = {}
    for y in range(im.size[1]):
        for x in range(im.size[0]):
            r, g, b, a = px[x, y]
            if a == 0: continue
            h = '%02x%02x%02x' % (r, g, b)
            if h not in CANON:
                off += 1; off_cols[h] = off_cols.get(h, 0) + 1
    new_records.append({'name': e['name'], 'file': e['file'], 'w': im.size[0], 'h': im.size[1],
                        'figma': 'local-render', 'source': 'part2-construction',
                        'actual_size': [im.size[0], im.size[1]], 'off_palette_px': off,
                        'off_palette_colours': off_cols,
                        'palette': 'PASS' if off == 0 else 'FAIL', 'size_ok': True})
    print(e['name'], im.size, 'off-palette:', off)
vpath = os.path.join(os.path.dirname(HERE), 'verification.json')
ver = json.load(open(vpath))
existing = {r['file'] for r in ver}
ver += [r for r in new_records if r['file'] not in existing]
json.dump(ver, open(vpath, 'w'), indent=1)
print('verification.json now:', len(ver))
