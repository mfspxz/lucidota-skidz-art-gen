#!/usr/bin/env python3
"""Stage 3 — weapons/items remaining forms (held overlays, ground) + weapon-linked fx.
Held/ground forms derive from the run-1 pickup sprites' own extracted pixel grids."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from core import *
from PIL import Image

REG = []
HERE = os.path.dirname(os.path.abspath(__file__))

def load_grid(name):
    cell, g = extract_hexgrid(os.path.join(PNG, name.replace('/', '_') + '.png'))
    return cell, g

def trim(g):
    rows = [r for r in g if any(c is not None for c in r)]
    if not rows: return rows
    cols = [i for i in range(len(g[0])) if any(r[i] is not None for r in g)]
    return [r[min(cols):max(cols) + 1] for r in rows]

def paste(canvas, g, ox, oy):
    for y, row in enumerate(g):
        for x, c in enumerate(row):
            if c is not None and 0 <= oy + y < len(canvas) and 0 <= ox + x < len(canvas[0]):
                canvas[oy + y][ox + x] = c
    return canvas

def blank(w, h):
    return [[None] * w for _ in range(h)]

WEAPONS = ['crowbar','lead_pipe','bottle','bottle_broken','brick','two_by_four','knife','shiv',
           'hammer','wrench','ulock','chain','umbrella','crutch','cone','molotov','baton',
           'taser','pepper_spray','handgun','fire_extinguisher']
for wname in WEAPONS:
    cell, g = load_grid('weapon/' + wname)
    g = trim(g)
    gh, gw = len(g), len(g[0])
    # ground form: half-scale (2 cells -> 1 px block at px2 render == cell/2) on 64x64 canvas, bottom-anchored
    ground = blank(32, 32)
    paste(ground, g, (32 - gw) // 2, 32 - gh)
    save_hexsprite(f'weapon/{wname}_ground', ground, 2, REG)
    # held overlay, std body canvas 16x24 cells: weapon at right hand (col 12-15, rows 9-16)
    held = blank(16, 24)
    paste(held, g, 16 - gw, 9)
    save_hexsprite(f'weapon/{wname}_held_std', held, 4, REG)
    # held overlay, player canvas 24x32: hand at col 19, rows 13-22
    heldp = blank(24, 32)
    paste(heldp, g, 24 - gw, 13)
    save_hexsprite(f'weapon/{wname}_held_player', heldp, 4, REG)
# chain held frame 1 = mirrored swing
cell, g = load_grid('weapon/chain')
g = trim(g)
held1 = blank(16, 24)
paste(held1, [list(reversed(r)) for r in g], 0, 9)
save_hexsprite('weapon/chain_held_std_1', held1, 4, REG)

# fists: 2-frame swing-arm overlays, both body sizes (authored char grids)
INK_ARM = {'t': HEX['panel'], 's': HEX['paper'], 'M': HEX['paperdim']}
FIST_STD_0 = ['.' * 16] * 10 + [
    '............tt..', '............tss.', '............tt..',
] + ['.' * 16] * 11
FIST_STD_1 = ['.' * 16] * 10 + [
    '............ttt.', '.............tss', '............tt..',
] + ['.' * 16] * 11
FIST_PL_0 = ['.' * 24] * 14 + [
    '....................tt..', '....................tss.', '....................tt..',
] + ['.' * 24] * 15
FIST_PL_1 = ['.' * 24] * 14 + [
    '....................ttt.', '.....................tss', '....................tt..',
] + ['.' * 24] * 15
save_sprite('weapon/fists_swing_std_0', FIST_STD_0, INK_ARM, 4, REG)
save_sprite('weapon/fists_swing_std_1', FIST_STD_1, INK_ARM, 4, REG)
save_sprite('weapon/fists_swing_player_0', FIST_PL_0, INK_ARM, 4, REG)
save_sprite('weapon/fists_swing_player_1', FIST_PL_1, INK_ARM, 4, REG)

# skateboard as weapon: swung read = ride board grid rotated 90 on a 64x64 canvas
cell, g = load_grid('ride/skateboard')
g = trim(g)
rot = [list(r) for r in zip(*g[::-1])]
can = blank(16, 16)
paste(can, rot, (16 - len(rot[0])) // 2, (16 - len(rot)) // 2)
save_hexsprite('weapon/skateboard', can, 4, REG)

# spray can as weapon: pink can + spray cone to the right
cell, g = load_grid('item/spray_pink')
g = trim(g)
can = blank(16, 16)
paste(can, g, 1, 4)
cone = [(7, 8), (8, 9), (9, 7), (10, 10), (9, 11), (11, 8), (12, 12), (8, 6), (11, 5), (13, 9)]
for x, y in cone:
    if 0 <= y < 16 and 0 <= x < 16:
        can[y][x] = HEX['pink']
save_hexsprite('weapon/spray_can', can, 4, REG)

# molotov thrown (rotated, lit) + flame patch
cell, g = load_grid('weapon/molotov')
g = trim(g)
rot = [list(r) for r in zip(*g[::-1])]
can = blank(16, 16)
paste(can, rot, (16 - len(rot[0])) // 2, (16 - len(rot)) // 2)
save_hexsprite('weapon/molotov_thrown', can, 4, REG)
FLAME = [
    '................',
    '.......y........',
    '......yo........',
    '......yoo.......',
    '.....yoooo......',
    '....yoodoo......',
    '....yodddo......',
    '.....yoooo......',
    '......yy........',
    '................',
]
save_sprite('fx/molotov_flame', FLAME, {'y': HEX['yellow'], 'o': HEX['orange'], 'd': HEX['danger']}, 4, REG)

# taser zap, pepper cone, extinguisher cloud (authored)
ZAP = [
    '................',
    '.........yy.....',
    '........yy......',
    '.......yy.......',
    '......yyyyyy....',
    '.....yy.........',
    '....yy..........',
    '...yy...........',
    '................',
]
save_sprite('fx/taser_zap', ZAP, {'y': HEX['yellow']}, 4, REG)
PCONE = ['.' * 16] * 16
pc = [list(r) for r in PCONE]
for i, (x, y) in enumerate([(3, 7), (4, 8), (5, 6), (6, 9), (7, 7), (8, 10), (9, 6), (10, 8), (11, 11), (12, 7), (13, 9), (7, 12), (10, 4), (12, 5)]):
    pc[y][x] = 'o'
save_sprite('fx/pepper_cone', [''.join(r) for r in pc], {'o': HEX['orange']}, 4, REG)
CLOUD = [
    '................',
    '....wwww........',
    '..wwwwwwww......',
    '.wwwwwwwwww.....',
    '.wwWWwwwwwww....',
    '..wwwwwwww......',
    '....wwww..w.....',
    '................',
]
save_sprite('fx/extinguisher_cloud', CLOUD, {'w': HEX['paperdim'], 'W': HEX['paper']}, 4, REG)

# backpack ground form (lying pack), authored
BP_GROUND = [
    '................',
    '................',
    '................',
    '.....pppp.......',
    '...pppppppp.....',
    '..ppPPPPPPpp....',
    '..pPPPPPPPPp....',
    '..pPpKKKKpPp....',
    '..pPPPPPPPPp....',
    '...pppppppp.....',
    '....KKKKKK......',
    '................',
]
save_sprite('item/backpack_ground', BP_GROUND, {'p': HEX['pink'], 'P': HEX['pinkhot'], 'K': HEX['ink']}, 4, REG)

json.dump(REG, open(os.path.join(HERE, 'stage3.json'), 'w'), indent=1)
print('stage3 sprites:', len(REG))
