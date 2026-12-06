#!/usr/bin/env python3
"""Stage 5b — park set, walls/decals, critter frames, weather, fx, UI,
extraction-based variants (dumpster open, tent colourways, tree bare, bench park,
SRO lit/unlit, warehouse roller), warmage cart."""
import json, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from core import *

REG = []
HERE = os.path.dirname(os.path.abspath(__file__))
def S(name, grid, pal, px=4):
    save_sprite(name, grid, pal, px, REG)
def SH(name, grid, px):
    save_hexsprite(name, grid, px, REG)
def load(name):
    return extract_hexgrid(os.path.join(PNG, name.replace('/', '_') + '.png'))

# ---------- extraction variants ----------
# dumpster open: lid raised above the body
cell, g = load('prop/dumpster')
gh, gw = len(g), len(g[0])
can = [[None] * gw for _ in range(gh + 5)]
for x in range(2, gw - 2):
    can[1][x] = HEX['olive']; can[2][x] = HEX['olive']
for x in range(1, gw - 1):
    can[0][x] = HEX['ink']
for y, row in enumerate(g):
    can[y + 5] = list(row)
SH('prop/dumpster_open', can, cell)
# tent colourways
cell, g = load('prop/tent')
for suffix, col in (('b', HEX['orange']), ('c', HEX['magenta'])):
    g2 = [[(col if c == HEX['greendim'] else c) for c in row] for row in g]
    SH(f'prop/tent_{suffix}', g2, cell)
# street tree, bare (winter): canopy -> sparse ink twigs
cell, g = load('prop/tree_street')
g2 = []
for y, row in enumerate(g):
    r2 = []
    for x, c in enumerate(row):
        if c == HEX['greendim']:
            r2.append(HEX['ink'] if (x * 7 + y * 13) % 7 == 0 else None)
        else:
            r2.append(c)
    g2.append(r2)
SH('prop/tree_street_bare', g2, cell)
# bench, park variant: frame rows -> greendim
cell, g = load('prop/bench')
g2 = [[(HEX['greendim'] if (c == HEX['ink'] and y >= 10) else c) for x, c in enumerate(row)] for y, row in enumerate(g)]
SH('prop/bench_park', g2, cell)
# SRO facade: unlit (lit windows -> ink) and lit (half the unlit window blocks -> yellow)
cell, g = load('building/sro_facade')
g_unlit = [[(HEX['ink'] if c in (HEX['orange'], HEX['yellow']) else c) for c in row] for row in g]
SH('building/sro_facade_unlit', g_unlit, cell)
g_lit = []
for y, row in enumerate(g):
    r2 = []
    for x, c in enumerate(row):
        if c == HEX['block'] and 0 < x < len(row) - 1 and row[x - 1] == HEX['tan'] and row[x + 1] == HEX['block']:
            r2.append(HEX['yellow'] if (x // 6 + y // 8) % 2 == 0 else c)
        else:
            r2.append(c)
    g_lit.append(r2)
SH('building/sro_facade_lit', g_lit, cell)
# warehouse roller-door variant: paperdim slatted door in the centre
cell, g = load('building/warehouse')
g2 = [list(r) for r in g]
for y in range(18, 46):
    for x in range(38, 58):
        if x < len(g2[0]):
            g2[y][x] = HEX['ink'] if y % 4 == 0 or x in (38, 57) else HEX['paperdim']
SH('building/warehouse_roller', g2, cell)

# ---------- park set ----------
def tree(name, canopy, shape):
    grid = []
    for i in range(32):
        row = ['.'] * 24
        if i < 20:
            wdt = shape(i)
            cx = 12
            for c in range(cx - wdt // 2, cx + wdt // 2):
                if 0 <= c < 24:
                    row[c] = 'G' if (c * 3 + i * 7) % 5 else 'g'
        elif i < 28:
            row[11] = 't'; row[12] = 't'
        else:
            for c in range(9, 16): row[c] = 'K'
        grid.append(''.join(row))
    S(name, grid, {'G': HEX['greendim'], 'g': HEX[canopy], 't': HEX['tan'], 'K': HEX['ink']})
tree('prop/park_tree_a', 'green', lambda i: max(4, 22 - abs(i - 9)))
tree('prop/park_tree_b', 'greendim', lambda i: max(4, 18 - abs(i - 8) * 2))
tree('prop/park_tree_c', 'olive', lambda i: max(4, 14 - abs(i - 10)))
BUSH = ['................','.....gggg.......','...ggGGGGgg.....','..gGGGGGGGGg....','.gGGgGGGGgGGg...','.gGGGGGGGGGGg...','..ggGGGGGGgg....','....K..K..K.....']
S('prop/park_bush', BUSH, {'g': HEX['greendim'], 'G': HEX['green'], 'K': HEX['ink']})
GRASS = ['.' * 16] * 10 + ['g..g...g....g...', '.g..g...g..g..g.', 'g.g.g.g.g.g.g.g.', '.g...g...g...g..'] + ['.' * 16] * 2
S('prop/park_grass', GRASS, {'g': HEX['greendim']})
PATH = ['pppppppppppppppp','pWWppWWppppWWppp','ppppppppppWWpppp','ppWWpppppppppppp','ppppppWWppWWpppp','pWWppppppppppWWp','ppppWWppWWpppppp','pppppppppppppppp']
S('prop/park_path', PATH, {'p': HEX['track'], 'W': HEX['paperdim']})
PICNIC = [
    '................................','....tttttttttttttttttttttt......','...tTTTTTTTTTTTTTTTTTTTTt.......',
    '..tttttttttttttttttttttttt......','....t..t......t......t..........','....t..t......t......t..........',
    '...ttt.ttt...ttt....ttt.........','................................',
]
PICNIC = [r.ljust(24, '.')[:24] for r in PICNIC]
S('prop/park_picnic_table', PICNIC, {'t': HEX['tan'], 'T': HEX['paperdim']})

# ---------- planter/bollards, drain, puddles ----------
PLANTER = [
    '................','................','.gggggggggggggg.','gGGGGGGGGGGGGGGg','gGgGGGGGGGGgGGg.','gggggggggggggggg',
    '.KKKKKKKKKKKKKK.','.K....K....K...K','................','................','................','................',
    '................','................','................','................',
]
PLANTER = [r.ljust(16, '.')[:16] for r in PLANTER]
S('prop/planter_bollards', PLANTER, {'g': HEX['greendim'], 'G': HEX['green'], 'K': HEX['grey']})
DRAIN = ['rrrrrrrrrrrrrrrr','rKKKKKKKKKKKKKKr','rKrrKrrKrrKrrKKr','rKrrKrrKrrKrrKKr','rKKKKKKKKKKKKKKr','rrrrrrrrrrrrrrrr','rrrrrrrrrrrrrrrr','rrrrrrrrrrrrrrrr']
S('prop/drain_grate', DRAIN, {'r': HEX['road'], 'K': HEX['ink']})
def puddle(name, seed_cells, streak):
    grid = [['.'] * 16 for _ in range(12)]
    for (x, y) in seed_cells:
        grid[y][x] = 'r'
    for (x, y) in streak:
        if grid[y][x] == 'r': grid[y][x] = 'n'
    S(name, [''.join(r) for r in grid], {'r': HEX['track'], 'n': HEX['neon']}, px=4)
blob = [(x, y) for y in range(3, 9) for x in range(2, 14) if (x - 8) ** 2 / 3 + (y - 6) ** 2 < 9]
puddle('prop/puddle_b', blob, [(5, 5), (6, 5), (10, 7)])
blob2 = [(x, y) for y in range(2, 10) for x in range(4, 13) if (x - 8) ** 2 / 2 + (y - 6) ** 2 / 3 < 8]
puddle('prop/puddle_c', blob2, [(7, 4), (8, 4), (9, 8)])

# ---------- alley tiles ----------
ASH = ['rrrrrrrrrrrrrrrr'] * 4 + ['rrpprrrrrrrpprrr','rrrrrrroorrrrrrr','rrpprrrrrrrrrrrr','rrrrpprrrpprrrrr','rrrrrrrpprrrrrrr','rrrrrrrrrrrrrrrr','rrrrrrrrrrrrrrrr','rrrrrrrrrrrrrrrr','rrrrrrrrrrrrrrrr','rrrrrrrrrrrrrrrr','rrrrrrrrrrrrrrrr','rrrrrrrrrrrrrrrr']
S('tile/ashtray_alley', ASH, {'r': HEX['road'], 'p': HEX['paperdim'], 'o': HEX['orange']})
PISS = ['rrrrrrrrrrrrrrrr'] * 5 + ['rrrrryyyyyrrrrrr','rrrryyyyyyyyrrrr','rrrryypyyyyyrrrr','rrrrryyyyyrrrrrr','rrrrrryyyrrrrrrr'] + ['rrrrrrrrrrrrrrrr'] * 6
S('tile/piss_alley', PISS, {'r': HEX['road'], 'y': HEX['paperdim'], 'p': HEX['yellow']})

# ---------- sprayable wall + brick corner/cap + SKIDZ tag ----------
MARK = []
for i in range(40):
    row = []
    for j in range(40):
        c = '.'
        edge = i in (1, 38) or j in (1, 38)
        if edge and (i + j) % 4 != 0: c = 'n'
        if i in (0, 39) or j in (0, 39): c = 'K'
        d2 = (i - 19.5) ** 2 + (j - 19.5) ** 2
        if 60 < d2 < 85: c = 'W'
        if d2 < 8: c = 'p'
        row.append(c)
    MARK.append(''.join(row))
S('wall/sprayable_marker', MARK, {'n': HEX['neon'], 'K': HEX['ink'], 'W': HEX['paper'], 'p': HEX['pink']})
CORNER = []
for i in range(16):
    row = []
    for j in range(16):
        if j < 8: c = 'b' if (i + j) % 3 else 'K'
        else: c = 'B' if (i + j) % 3 else 'K'
        row.append(c)
    CORNER.append(''.join(row))
S('wall/brick_corner', CORNER, {'b': HEX['block'], 'B': HEX['panel'], 'K': HEX['ink']})
CAP = ['pppppppppppppppp','pKKKKKKKKKKKKKKp'] + ['bKbKbKbKbKbKbKbK'] * 4 + ['KbKbKbKbKbKbKbKb'] * 2
S('wall/brick_cap', CAP, {'p': HEX['paperdim'], 'K': HEX['ink'], 'b': HEX['block']})
FONT5 = {
    'S': ['.1111','1....','.111.','....1','1111.'], 'K': ['1...1','1..1.','111..','1..1.','1...1'],
    'I': ['111',' .1. ',' .1. ',' .1. ','111'], 'D': ['1110.','1..1.','1..1.','1..1.','1110.'],
    'Z': ['11111','...1.','..1..','.1...','11111'],
}
def big_text(word):
    rows = [''] * 5
    for ch in word:
        g = FONT5[ch]
        w = len(g[0])
        for i in range(5):
            rows[i] += g[i].replace('1', 'XX').replace('.', '..') + '..'
    out = []
    for r in rows:
        out.append(r); out.append(r)
    return out
tag = ['K' * 34] + ['K' + r.ljust(32, '.')[:32] + 'K' for r in big_text('SKIDZ')] + ['K' * 34]
S('graffiti/tag_skidz', tag, {'K': HEX['ink'], 'X': HEX['pink']}, px=4)

# ---------- ground decals ----------
CHALK = ['................','..pppp..........','..p..p..pppp....','..pppp..p..p....','..p..p..pppp....','..p..p..........','..pppp..pppp....','................','................','....p..p........','................','................','................','................','................','................']
S('decal/chalk', CHALK, {'p': HEX['paperdim']})
ARR = ['................','.......nn.......','......nnnn......','.....nnnnnn.....','....nnnnnnnn....','.......nn.......','.......nn.......','.......nn.......','.......nn.......','................','................','................','................','................','................','................']
S('decal/arrow', ARR, {'n': HEX['neon']})
STAIN = ['................','................','.....bbbb.......','...bbbbbbbb.....','..bbbbbbbbbb....','..bbbbbbKbbb....','...bbbbbbbb.....','.....bbbb.......','................','................','................','................','................','................','................','................']
S('decal/stain', STAIN, {'b': HEX['block'], 'K': HEX['ink']})
CW = []
for i in range(8):
    row = ''
    for j in range(32):
        row += 'W' if (j // 4) % 2 == 0 and (i * 31 + j * 7) % 11 else 'r'
    CW.append(row)
S('decal/crosswalk', CW, {'W': HEX['paperdim'], 'r': HEX['road']}, px=4)

# ---------- critters ----------
PIG = [
    '................','................','.....gggggg.....','....gggggggg....','...ggGGGGGGgg...',
    '...gGGGGGGGGg...','..ogGGGGGGGG....','...gggggggg.....','....g....g......','...oo....oo.....',
    '................','................',
]
S('critter/pigeon_0', PIG, {'g': HEX['grey'], 'G': HEX['greendim'], 'o': HEX['orange']})
PIG1 = [r for r in PIG]
PIG1[2] = '................'
PIG1[3] = '.....gggggg.....'
PIG1[4] = '....gggggggg....'
PIG1[5] = '...ggGGGGGGgg...'
PIG1[6] = '...gGGGGGGGGg...'
PIG1[7] = '..ogggggggg.....'
S('critter/pigeon_1', PIG1, {'g': HEX['grey'], 'G': HEX['greendim'], 'o': HEX['orange']})
save_sprite('critter/pigeon_0_flip', mirror_rows(PIG), {'g': HEX['grey'], 'G': HEX['greendim'], 'o': HEX['orange']}, 4, REG)
# seagull wings-up: paper wings above the body
cell, g = load('critter/seagull')
g2 = [list(r) for r in g]
body_top = min(y for y, row in enumerate(g) if any(c is not None for c in row))
for i in range(5):
    for (x, y) in ((2 + i, body_top - 1 - i), (len(g[0]) - 3 - i, body_top - 1 - i)):
        if 0 <= y < len(g2) and 0 <= x < len(g2[0]):
            g2[y][x] = HEX['paper']
SH('critter/seagull_wingsup', g2, cell)
# critter frame-1s: stride the bottom rows in colour space
def hex_stride(name, leg_rows):
    cell, g = load(name)
    g2 = [list(r) for r in g]
    mid = len(g[0]) / 2
    for y in leg_rows:
        row = g[y]
        new = [None] * len(row)
        for x, c in enumerate(row):
            if c is not None:
                nx = x - 1 if x < mid else x + 1
                if 0 <= nx < len(row): new[nx] = c
            else:
                if new[x] is None: new[x] = None
        for x, c in enumerate(row):
            if c is None: new[x] = None
        g2[y] = new
    return cell, g2
cell, g2 = hex_stride('critter/crow', range(12, 16))
SH('critter/crow_1', g2, cell)
cell, g2 = hex_stride('critter/rat', range(11, 15))
SH('critter/rat_1', g2, cell)
cell, g2 = hex_stride('critter/cat', range(11, 16))
SH('critter/cat_walking', g2, cell)
cell, g2 = hex_stride('critter/dog', range(11, 16))
SH('critter/dog_1', g2, cell)

# ---------- weather ----------
cell, g = load('fx/rain_streaks')
g2 = [[(c if (x * 13 + y * 7) % 5 < 2 else None) for x, c in enumerate(row)] for y, row in enumerate(g)]
SH('fx/rain_drizzle', g2, cell)
g3 = [list(r) for r in g]
for y, row in enumerate(g):
    for x, c in enumerate(row):
        if c is not None and x + 1 < len(row):
            g3[y][x + 1] = c
SH('fx/rain_storm', g3, cell)
SNOW = [['.'] * 16 for _ in range(16)]
for (x, y) in [(1, 2), (5, 0), (9, 3), (13, 1), (3, 6), (7, 8), (11, 6), (15, 8), (0, 11), (4, 13), (8, 11), (12, 14), (14, 12), (6, 15), (10, 15), (2, 9)]:
    SNOW[y][x] = 'W'
S('fx/snow_fall', [''.join(r) for r in SNOW], {'W': HEX['paper']})
cell, g = load('fx/splash')
g2 = [list(r) for r in g]
for y in range(1, len(g) // 2):
    for x, c in enumerate(g[y]):
        if c is not None and g2[y - 1][x] is None:
            g2[y - 1][x] = c; g2[y][x] = None
SH('fx/splash_1', g2, cell)
DEB_P = ['................','..pp............','....pppp........','..pp............','......pp..pp....','................','....pp..........','................','................','................','................','................','................','................','................','................']
S('fx/debris_paper', DEB_P, {'p': HEX['paperdim']})
DEB_L = ['................','..gg............','....GGgg........','..gg............','......oo..gg....','................','....GG..........','................','................','................','................','................','................','................','................','................']
S('fx/debris_leaves', DEB_L, {'g': HEX['greendim'], 'G': HEX['green'], 'o': HEX['olive']})
DAWN = [['p' * 16]] * 2 + [['b' * 16]] * 3 + [['m' * 16]] * 3 + [['o' * 16]] * 3 + [['y' * 16]] * 3 + [['W' * 16]] * 2
S('fx/dawn_card', [''.join(r) for r in DAWN], {'p': HEX['panel'], 'b': HEX['block'], 'm': HEX['magenta'], 'o': HEX['orange'], 'y': HEX['yellow'], 'W': HEX['paper']})
DUSK = [['W' * 16]] * 2 + [['y' * 16]] * 3 + [['o' * 16]] * 3 + [['k' * 16]] * 3 + [['m' * 16]] * 3 + [['p' * 16]] * 2
S('fx/dusk_card', [''.join(r) for r in DUSK], {'W': HEX['paper'], 'y': HEX['yellow'], 'o': HEX['orange'], 'k': HEX['pink'], 'm': HEX['magenta'], 'p': HEX['panel']})
PUFF = ['................','.....gggg.......','...gggggggg.....','....gggg........','................','................','................','................']
S('fx/exhaust_puff', PUFF, {'g': HEX['grey']})
SMOKE = ['................','......pp........','.....pppp.......','....ppPPpp......','....pppp........','...pp..pp.......','................','................','................','................','................','................','................','................','................','................']
S('fx/dumpster_smoke', SMOKE, {'p': HEX['grey'], 'P': HEX['panel']})

# ---------- fx singles ----------
def ring(name, size, colours):
    grid = []
    c = (size - 1) / 2
    for y in range(size):
        row = ''
        for x in range(size):
            d = math.sqrt((x - c) ** 2 + (y - c) ** 2)
            ch = '.'
            for rad, cc in colours:
                if abs(d - rad) < 0.8: ch = cc
            row += ch
        grid.append(row)
    return grid
S('fx/pickup_glow', ring('glow', 16, [(3, 'W'), (5, 'y'), (7, 'o')]), {'W': HEX['paper'], 'y': HEX['yellow'], 'o': HEX['orange']})
SPK = ['........','...W....','...W....','.W.W.W..','..WWW...','....W...','...W....','........']
SPK = ['...W....','...W....','.W.W.W..','..WWW...','...W....','..W.W...','...W....','........']
S('fx/sparkle', SPK, {'W': HEX['paper']}, px=4)
NAR = ['............','.....nn.....','......nn....','.......nn...','..nnnnnnnnn.','...nnnnnnnn.','.......nn...','......nn....','.....nn.....','............','............','............']
S('fx/neon_arrow', NAR, {'n': HEX['neon']})
for nm, seed in (('b', [(4, 4), (5, 5), (6, 4), (5, 6), (7, 5), (3, 5), (5, 3)]),
                 ('c', [(8, 3), (9, 4), (10, 3), (9, 5), (11, 4), (8, 5), (10, 5)]),
                 ('d', [(3, 9), (4, 10), (5, 9), (4, 11), (6, 10), (3, 10), (5, 10), (12, 12), (13, 12)])):
    grid = [['.'] * 16 for _ in range(16)]
    for (x, y) in seed: grid[y][x] = 'p'
    S(f'fx/splatter_{nm}', [''.join(r) for r in grid], {'p': HEX['pink']})
SWEAT = ['................','....n...........','................','.......n........','................','..n.............','................','................','................','................','................','................','................','................','................','................']
S('fx/sweat_drops', SWEAT, {'n': HEX['neon']})

# ---------- UI ----------
from PIL import Image, ImageDraw
def pil_sprite(name, size, draw_fn):
    im = Image.new('RGBA', size, (0, 0, 0, 0))
    dr = ImageDraw.Draw(im)
    draw_fn(dr, size)
    path = os.path.join(PNG, name.replace('/', '_') + '.png')
    im.save(path)
    REG.append({'name': name, 'file': path, 'w': size[0], 'h': size[1], 'part': 2})
def C(h): return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4)) + (255,)
def minimap(dr, size):
    w, h = size
    dr.rectangle([0, 0, w - 1, h - 1], fill=C(HEX['panel']))
    dr.rectangle([6, 6, w - 7, h - 7], fill=C(HEX['background']))
    for (x, y) in ((0, 0), (w - 16, 0), (0, h - 16), (w - 16, h - 16)):
        dr.rectangle([x, y, x + 15, y + 15], fill=C(HEX['paper']))
pil_sprite('ui/minimap_frame', (264, 172), minimap)
def dialogue(dr, size):
    w, h = size
    dr.rectangle([0, 0, w - 1, h - 1], fill=C(HEX['paper']))
    dr.rectangle([0, 0, w - 1, 7], fill=C(HEX['ink']))
    dr.rectangle([0, h - 8, w - 1, h - 1], fill=C(HEX['ink']))
    dr.rectangle([8, h - 24, 120, h - 12], fill=C(HEX['panel']))
pil_sprite('ui/dialogue_frame', (256, 96), dialogue)
def plate(dr, size):
    dr.rectangle([0, 0, 111, 111], fill=C(HEX['ink']))
    dr.rectangle([6, 6, 105, 105], fill=C(HEX['panel']))
    dr.rectangle([12, 12, 99, 99], fill=C(HEX['background']))
pil_sprite('ui/portrait_plate', (112, 112), plate)
BTN = {
    'ui/btn_use': (['................','......pp........','.....pppp.......','.....ppppp......','....pppppp......','....pppp.......','....ppp.........','................','................','................','................','................','................','................','................','................'], {'p': HEX['paper']}),
    'ui/btn_run': (['................','................','................','....bbb.........','...bbbbb........','..bbbbbbb.......','..bbbbbb........','...bbbb.........','....bb..........','................','................','................','................','................','................','................'], {'b': HEX['ink']}),
    'ui/btn_act': (['................','.......yy.......','.......yy.......','.......yy.......','.......yy.......','.......yy.......','.......yy.......','................','.......yy.......','................','................','................','................','................','................','................'], {'y': HEX['yellow']}),
    'ui/btn_spray': (['................','.......kk.......','......kWWk......','......kWWk......','.....kkkkkk.....','.....kppppk.....','.....kppppk.....','.....kppppk.....','.....kppppk.....','......kkkk......','................','................','................','................','................','................'], {'k': HEX['ink'], 'W': HEX['paper'], 'p': HEX['pink']}),
}
for nm, (grid, pal) in BTN.items():
    S(nm, grid, pal)
for cname, chex in (('pink', 'pink'), ('green', 'green'), ('neon', 'neon'), ('orange', 'orange'), ('yellow', 'yellow')):
    can = ['..KKKK..','.KXXXXK.','.KXXXXK.','.KKKKKK.','..KXXK..','..KXXK..','..KXXK..','..KXXK..','..KXXK..','...KK...','........','........']
    S(f'ui/spray_can_{cname}', can, {'K': HEX['ink'], 'X': HEX[chex]})
HALF = []
for i in range(12):
    row = ''
    for j in range(12):
        row += 'W' if (i % 3 == 0 and j % 3 == 0) else '.'
    HALF.append(row)
S('ui/menu_halftone', HALF, {'W': HEX['paper']}, px=8)
S('ui/menu_tape', ['pppppppppppppppppppppppp','pWWWWWWWWWWWWWWWWWWWWWWp','pppppppppppppppppppppppp','pppppppppppppppppppppppp','........................','........................','........................','........................'], {'p': HEX['paperdim'], 'W': HEX['paper']}, px=4)
STAR2 = ['......yy........','......yy........','.....yyyy.......','yyyyyyyyyyyy....','..yyyyyyyy......','....yyyy........','...yyy..yyy.....','..yy......yy....','................','................','................','................']
S('ui/menu_sticker_star', STAR2, {'y': HEX['yellow']})
SAVE = ['................','................','......yyyy......','....yyyyyyyy....','...yyyyyyyyyy...','..yyyyyyyyyyyy..','.oooooooooooooo.','.KKKKKKKKKKKKK K.'.replace(' ', ''),'.KKKKKKKKKKKKKK.','................','................','................','................','................','................','................']
SAVE = [r.ljust(16, '.')[:16] for r in SAVE]
S('ui/save_dawn', SAVE, {'y': HEX['yellow'], 'o': HEX['orange'], 'K': HEX['panel']})
S('ui/reticle_spray', ring('r', 12, [(5, 'n'), (0, 'n')]), {'n': HEX['neon']})
S('ui/reticle_interact', ring('r', 12, [(5, 'W')]), {'W': HEX['paper']})

# ---------- warmage dream cart ----------
CART = [
    '........................','........................','....tt......pp..........','...tTTt....pPPp.........',
    '..tttttt..pppppp..gg....','..tTTTTt.pPPPPPPp.gGGg..','..tttttt.pppppppp.gGGg..','...gggggggggggggggggg...',
    '...g..............g.....','...g..............g.....','....K............K......','...K.K..........K.K.....',
    '........................','........................','........................','........................',
]
CART = [r.ljust(24, '.')[:24] for r in CART]
S('prop/warmage_cart', CART, {'t': HEX['tan'], 'T': HEX['paperdim'], 'p': HEX['pink'], 'P': HEX['pinkhot'], 'g': HEX['grey'], 'G': HEX['greendim'], 'K': HEX['ink']})

json.dump(REG, open(os.path.join(HERE, 'stage5b.json'), 'w'), indent=1)
print('stage5b sprites:', len(REG))
