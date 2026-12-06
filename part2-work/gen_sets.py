#!/usr/bin/env python3
"""Stage 5a — authored set pieces: roofs, pig pen, houses, signage, landmarks,
station, streetlight master, shelter, park set, walls/decals, fx, UI."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from core import *

REG = []
HERE = os.path.dirname(os.path.abspath(__file__))
def S(name, grid, pal, px=4):
    save_sprite(name, grid, pal, px, REG)

# ---------------- roof set ----------------
ROOF_SURF = [
    'bbbbbbbbbbbbbbbb','bttttttttttttttb','btpppppppppppptb','btpcccppppcccppb',
    'btpppppppppppptb','btppppcccppppptb','btpppppppppppptb','btppcccppppccc b'.replace(' ','p'),
    'btpppppppppppptb','btppppppcccppptb','btpcccpppppppptb','btpppppppppppptb',
    'btppppcccppppptb','btpppppppppppptb','bttttttttttttttb','bbbbbbbbbbbbbbbb',
]
S('roof/roof_surface', ROOF_SURF, {'b': HEX['block'], 't': HEX['track'], 'p': HEX['panel'], 'c': HEX['contours']})
AC = [
    '................','..gggggggggggg..','.gGGGGGGGGGGGGg.','.gGggggggggggGg.','.gGgKKKKKKKKgGg.',
    '.gGgKggggggKgGg.','.gGgKggKKggKgGg.','.gGgKggggggKgGg.','.gGgKKKKKKKKgGg.','.gGGGGGGGGGGGGg.',
    '..gggggggggggg..','...K..K....K....',
]
S('roof/roof_ac_unit', AC, {'g': HEX['grey'], 'G': HEX['paperdim'], 'K': HEX['ink']})
VENT = [
    '............','.....pp.....','....pppp....','...pWWWWp...','....pppp....','.....pp.....',
    '.....pp.....','.....pp.....','....pppp....','...pppppp...','..pppppppp..','..KKKKKKKK..',
]
S('roof/roof_vent', VENT, {'p': HEX['grey'], 'W': HEX['paper'], 'K': HEX['ink']})
TOWER = [
    '.......pp.......','......pppp......','.....pppppp.....','....pppppppp....','...tttttttttt...',
    '..tttttttttttt..','..tWWttttttWWt..','..tttttttttttt..','..tWWttttttWWt..','..tttttttttttt..',
    '...tttttttttt...','....t......t....','....t......t....','...t........t...','...t........t....',
    '..t..........t..','..t..........t..','.t............t.','.t............t.','tt............tt',
    'K..............K','K..............K','KK............KK','KKK..........KKK',
]
S('roof/roof_water_tower', TOWER, {'p': HEX['danger'], 't': HEX['tan'], 'W': HEX['paper'], 'K': HEX['ink']})
HUT = [
    '................','.pppppppppppppp.','pppppppppppppppp','pbbbbbbbbbbbbbbp','pbbbbbKKKKbbbppp'.replace('ppp','bbp'),
    'pbbbbKppppKbbbp.','pbbbbKppppKbbbp.','pbbbbKppppKbbbp.','pbbbbKKKKKKbbbp.','pbbbbbbbbbbbbbp.',
    'pbbbbbbDDbbbbbp.','pbbbbbbDDbbbbbp.','pbbbbbbDDbbbbbp.','pbbbbbbDDbbbbbp.','.pppppppppppppp.','................',
]
S('roof/roof_access_hut', HUT, {'p': HEX['paperdim'], 'b': HEX['block'], 'K': HEX['ink'], 'D': HEX['panel']})
ANT = [
    '.....KK.....','.....KK.....','....KKKK....','.....KK.....','..K.KKKK.K..','...K.KK.K...',
    '.....KK.....','.K...KK...K.','..K..KK..K..','.....KK.....','.....KK.....','.....KK.....',
    '....KKKK....','....K..K....','...KK..KK...','..KKK..KKK..',
]
S('roof/roof_antenna', ANT, {'K': HEX['grey']})

# ---------------- pig pen set ----------------
FENCE = [
    'tttttttttttttttttttttttttttttttt','t..t......t......t......t......t','tttttttttttttttttttttttttttttttt',
    't..t......t......t......t......t','t..t......t......t......t......t','tttttttttttttttttttttttttttttttt',
    't..t......t......t......t......t','oooooooooooooooooooooooooooooooo','oooooooooooooooooooooooooooooooo',
    'gggggggggggggggggggggggggggggggg','gggggggggggggggggggggggggggggggg','gggggggggggggggggggggggggggg',
]
S('pigpen/pigpen_fence', FENCE, {'t': HEX['tan'], 'o': HEX['olive'], 'g': HEX['block']})
MUD = [
    'oooooooooooooooo','ooGGooooooGGoooo','oGGGGooooGGGGooo','ooGGoooooooooooo','ooooooTTTToooooo',
    'ooooTTTTTTTToooo','oooTTTTTTTTTT oo'.replace(' ', 'o'),'ooooTTTTTTTToooo','ooooooTTTToooooo','oooooooooooooooo',
    'ooGGoooooooGGooo','oGGGGooooooGGGo o'.replace(' ', 'o'),'ooGGoooooooooooo','ooooooooTTTToooo','oooooooTTTTTTooo','oooooooooooooooo',
]
S('pigpen/pigpen_mud', MUD, {'o': HEX['olive'], 'G': HEX['greendim'], 'T': HEX['tan']})
TROUGH = [
    '................','................','.gggggggggggggg.','gGGGGGGGGGGGGGGg','gGppppppppppppGg',
    '.gggggggggggggg.','..g..........g..','..K..........K..',
]
S('pigpen/pigpen_trough', TROUGH, {'g': HEX['grey'], 'G': HEX['paperdim'], 'p': HEX['pink'], 'K': HEX['ink']})
SIGN = [
    'pppppppppppppppppppppppp','pbbbbbbbbbbbbbbbbbbbbbbp','pb....ss..........bbbp'.replace('bbb','bbb'),
    'pb..ssssss...pppp..bbbp.','pb.ssssssss.pppppp.bbbp.','pb..ssssss...pppp..bbbp.','pb....ss..........bbbp.',
    'pbbbbbbbbbbbbbbbbbbbbbbp','pppppppppppppppppppppppp','.........tt.............','.........tt.............','.........tt.............',
]
S('pigpen/pigpen_sign', SIGN, {'p': HEX['paperdim'], 'b': HEX['panel'], 's': HEX['pinkhot'], 't': HEX['tan']})
STATION = [
    'b'*50,
    'b' + 'K'*48 + 'b',
    'b' + 'K' + 'p'*46 + 'K' + 'b',
    'b' + 'K' + 'p' + 'W'*10 + 'p' + 'W'*10 + 'p' + 'W'*10 + 'p' + 'W'*9 + 'p' + 'K' + 'b',
    'b' + 'K' + 'p'*46 + 'K' + 'b',
    'b' + 'K'*48 + 'b',
    'b' + 'K' + 'b'*46 + 'K' + 'b',
    'b' + 'K' + 'b' + 'W'*6 + 'b'*8 + 'W'*6 + 'b'*8 + 'W'*6 + 'b'*7 + 'K' + 'b',
    'b' + 'K' + 'b' + 'W'*6 + 'b'*8 + 'W'*6 + 'b'*8 + 'W'*6 + 'b'*7 + 'K' + 'b',
    'b' + 'K' + 'b'*46 + 'K' + 'b',
    'b' + 'K' + 'b'*20 + 'DD' + 'b'*22 + 'K' + 'b',
    'b' + 'K' + 'b'*20 + 'DD' + 'b'*22 + 'K' + 'b',
    'b' + 'K' + 'b'*20 + 'DD' + 'b'*22 + 'K' + 'b',
    'b' + 'K' + 'b'*20 + 'DD' + 'b'*22 + 'K' + 'b',
    'b' + 'K'*48 + 'b',
    'K'*50,
    't..t......t......t......t......t......t......t..',
    'tttttttttttttttttttttttttttttttttttttttttttttttt',
    't..t......t......t......t......t......t......t..',
    'oooooooooooooooooooooooooooooooooooooooooooooooo',
    'ooGGooooooTTTTTTTTooooooGGoooooooooooooooooooooo',
    'oGGGGoooTTTTTTTTTTTToooGGGGooooooooooooooooooooo',
    'ooGGooooooTTTTTTTTooooooGGoooooooooooooooooooooo',
    'oooooooooooooooooooooooooooooooooooooooooooooooo',
    'oooooooooooooooooooooooooooooooooooooooooooooooo',
    'oooooooooooooooooooooooooooooooooooooooooooooooo',
    'oooooooooooooooooooooooooooooooooooooooooooooooo',
    'oooooooooooooooooooooooooooooooooooooooooooooooo',
    'oooooooooooooooooooooooooooooooooooooooooooooooo',
    'oooooooooooooooooooooooooooooooooooooooooooooooo',
]
S('building/pigpen_station', STATION, {'b': HEX['block'], 'K': HEX['ink'], 'p': HEX['pink'], 'W': HEX['paper'], 'D': HEX['panel'], 't': HEX['tan'], 'o': HEX['olive'], 'G': HEX['greendim']}, px=2)
YARD = [
    'tttttttttttttttttttttttttttttttt','t..t......t......t......t......t','tttttttttttttttttttttttttttttttt',
    'oooooooooooooooooooooooooooooooo','ooGGooooooTTTTTTTToooooooooooooo','oGGGGoooTTTTTTTTTTTToooooooooooo',
    'ooGGooooooTTTTTTTTooooooPPPPoooo','ooooooooooooooooooooooPPPPPPPPo o'.replace(' ','o'),'oooooooooooooooooooooPPPPPPPPPPP','oooooooooooooooooooooPPPPPPPPPPP',
    'ooooooooooooooooooooooPPPPPPPo o'.replace(' ','o'),'oooooooooooooooooooooooPPPPooooo','oooooooooooooooooooooooooooooooo',
    'oooooooooooooooooooooooooooooooo','ooooGGooooooooooooooooooooGGoooo','oooGGGGooooooooooooooooooGGGGooo','ooooGGooooooooooooooooooooGGoooo',
    'oooooooooooooooooooooooooooooooo','oooooooooooooooooooooooooooooooo','oooooooooooooooooooooooooooooooo','oooooooooooooooooooooooooooooooo',
    'oooooooooooooooooooooooooooooooo','oooooooooooooooooooooooooooooooo','oooooooooooooooooooooooooooooooo','oooooooooooooooooooooooooooooooo',
]
S('pigpen/pigpen_yard', YARD, {'t': HEX['tan'], 'o': HEX['olive'], 'G': HEX['greendim'], 'T': HEX['tan'], 'P': HEX['pinkhot']})

# ---------------- houses ----------------
HOUSE = [
    '........................................',
    '..................KK....................',
    '.................KrrK...................',
    '................KrrrrK..................',
    '...............KrrrrrrK.................',
    '..............KrrrrrrrrK................',
    '.............KrrrrrrrrrrK...............',
    '............KKKKKKKKKKKKKK..............',
    '...........wwwwwwwwwwwwwwww.............',
    '...........wWWwwWWWWwwWWww..............',
    '...........wWWwwWWWWwwWWww..............',
    '...........wwwwwwwwwwwwwwww.............',
    '...........wwWWWWwwwwWWWWww.............',
    '...........wwWWWWwwwwWWWWww.............',
    '...........wwwwwwwwwwwwwwww.............',
    '...........wwwwwwDDwwwwwwww.............',
    '...........wwwwwwDDwwwwwwww.............',
    '...........wwwwwwDDwwwwwwww.............',
    '...........wwwwwwDDwwwwwwww.............',
    '...........wwwwwwwwwwwwwwww.............',
    '...........KKKKKKKKKKKKKKKK.............',
    '........................................',
    '........................................',
    '........................................',
]
HPAL = {'K': HEX['ink'], 'r': HEX['block'], 'w': HEX['panel'], 'W': HEX['yellow'], 'D': HEX['danger']}
S('building/house_a', HOUSE, HPAL)
S('building/house_b', HOUSE, {'K': HEX['ink'], 'r': HEX['danger'], 'w': HEX['olive'], 'W': HEX['paper'], 'D': HEX['panel']})
PORCH = [r for r in HOUSE]
PORCH[15] = '...........wKwwwwDDwwwwKww.............'
PORCH[16] = '...........wKwwwwDDwwwwKww.............'
PORCH[17] = '...........wKwwwwDDwwwwKww.............'
PORCH[18] = '...........wKwwwwDDwwwwKww.............'
PORCH[19] = '...........wKKKKKDDKKKKKww.............'
S('building/house_c_porch', PORCH, {'K': HEX['ink'], 'r': HEX['block'], 'w': HEX['grey'], 'W': HEX['yellow'], 'D': HEX['panel']})

# ---------------- window light set ----------------
def win(pane):
    g = ['KKKKKKKK','KppppppK','KpwwwwpK','KpwwwwpK','KppppppK','KpwwwwpK','KpwwwwpK','KppppppK','KKKKKKKK','........','........','........']
    return [r.replace('w', pane) for r in g]
S('building/window_lit_warm', win('y'), {'K': HEX['ink'], 'p': HEX['paperdim'], 'y': HEX['yellow']})
S('building/window_lit_cool', win('n'), {'K': HEX['ink'], 'p': HEX['paperdim'], 'n': HEX['neon']})
S('building/window_lit_neon', win('k'), {'K': HEX['ink'], 'p': HEX['paperdim'], 'k': HEX['pink']})

# ---------------- signage ----------------
FONT = {
    'H': ['101','101','111','101','101'], 'O': ['111','101','101','101','111'],
    'T': ['111','010','010','010','010'], 'E': ['111','100','111','100','111'],
    'L': ['100','100','100','100','111'], 'B': ['110','101','110','101','110'],
    'A': ['111','101','111','101','101'], 'R': ['110','101','110','101','101'],
    'P': ['111','101','111','100','100'], 'N': ['101','111','111','111','101'],
    'C': ['111','100','100','100','111'], 'F': ['111','100','111','100','100'],
    'S': ['011','100','010','001','110'], 'U': ['101','101','101','101','111'],
}
def text_rows(word):
    rows = [''] * 5
    for ch in word:
        g = FONT[ch]
        for i in range(5):
            rows[i] += g[i] + '0'
    return [r[:-1] for r in rows]
def sign(name, word, colour):
    tr = text_rows(word)
    w = len(tr[0]) + 4
    grid = ['p' * w, 'p' + 'b' * (w - 2) + 'p']
    for r in tr:
        grid.append('pb' + r.replace('1', 'X').replace('0', 'b') + 'bp')
    grid += ['p' + 'b' * (w - 2) + 'p', 'p' * w]
    S(name, grid, {'p': HEX['panel'], 'b': HEX['background'], 'X': HEX[colour]})
sign('sign/sign_hotel', 'HOTEL', 'pink')
sign('sign/sign_bar', 'BAR', 'neon')
sign('sign/sign_open', 'OPEN', 'green')
sign('sign/sign_cafe', 'CAFE', 'orange')
STAR = ['.......X........','.......X........','..X....X....X...','.XXX...X...XXX..','..XXXXXXXXXXXX..','....XXXXXXXX....','.....XXXXXX.....','....XXXXXXXX....','...XXX.XX.XXX...','...XX..XX..XX...','..X....XX....X..','................']
S('sign/sign_pawn_star', STAR, {'X': HEX['yellow']})
CROSS = ['................','.......pp.......','.......pp.......','.......pp.......','....pppppppp....','....pppppppp....','.......pp.......','.......pp.......','.......pp.......','.......pp.......','................','................']
S('sign/sign_pharmacy_cross', CROSS, {'p': HEX['green']})
CUP = ['................','....pppppp......','...pWWWWWWp.....','...pWWWWWWp..p..','...pWWWWWWpp.p..','....pppppp..p...','.....pppp.......','..pppppppp......','................','................','................','................']
S('sign/sign_cafe_cup', CUP, {'p': HEX['orange'], 'W': HEX['paper']})

# ---------------- millennium gate + cranes + station ----------------
GATE = []
gate_top = 'KK' + 'd' * 60 + 'KK'
GATE.append(gate_top)
GATE.append('dd' + 'K' * 60 + 'dd')
for i in range(4):
    GATE.append('dd' + 'K' + 'y' * 58 + 'K' + 'dd')
GATE.append('dd' + 'K' * 60 + 'dd')
GATE.append('KK' + 'd' * 60 + 'KK')
for i in range(24):
    row = ['.'] * 64
    for c in list(range(2, 8)) + list(range(56, 62)):
        row[c] = 'd'
    for c in list(range(3, 7)) + list(range(57, 61)):
        row[c] = 'K' if i % 6 == 5 else 'd'
    if i == 8:
        for c in list(range(2, 8)) + list(range(56, 62)):
            row[c] = 'y'
    GATE.append(''.join(row))
S('landmark/millennium_gate', GATE, {'K': HEX['ink'], 'd': HEX['danger'], 'y': HEX['yellow']})
OVER = ['KK' + 'd' * 60 + 'KK'] + ['dd' + 'K' * 60 + 'dd'] * 3 + ['KK' + 'd' * 60 + 'KK'] + ['.' * 64] * 7
S('landmark/millennium_gate_overhead', OVER, {'K': HEX['ink'], 'd': HEX['danger']})
CRANE = []
for i in range(40):
    row = ['.'] * 48
    if i < 4:
        for c in range(4, 44): row[c] = 'g'
    if i == 4:
        for c in range(4, 44): row[c] = 'K'
    if 4 <= i < 36:
        row[6] = 'g'; row[7] = 'g'; row[40] = 'g'; row[41] = 'g'
        if i % 5 == 0:
            row[8] = 'g'; row[39] = 'g'
    if i in (10, 11):
        row[38] = 'K'; row[39] = 'K'
    if 12 <= i < 20:
        row[38] = 'K'
    if i in (20, 21, 22):
        for c in range(36, 41): row[c] = 'y'
    if i >= 36:
        for c in range(3, 10): row[c] = 'K'
        for c in range(38, 45): row[c] = 'K'
    CRANE.append(''.join(row))
S('landmark/port_crane_ground', CRANE, {'g': HEX['grey'], 'K': HEX['ink'], 'y': HEX['yellow']})
COVER = [('g' * 48), ('K' * 48)] + ['.' * 48] * 2 + [('......' + 'K' * 4 + '.' * 38)] * 4 + ['.' * 48] * 8
S('landmark/port_crane_overhead', COVER, {'g': HEX['grey'], 'K': HEX['ink']})
ENT = [
    'pppppppppppppppppppppppppppppppp','pKKKKKKKKKKKKKKKKKKKKKKKKKKKKp','pKnnnnnnnnnnnnnnnnnnnnnnnnnnKp',
    'pKKKKKKKKKKKKKKKKKKKKKKKKKKKKp','pbbbbbbbbbbbbbbbbbbbbbbbbbbbbp','pbbbbbbbbbbbbbbbbbbbbbbbbbbbbp',
    'pbbbWWWWWbbbbbbWWWWWbbbbbbbp'.replace('bbb','bbb'),'pbbbWWWWWbbbbbbWWWWWbbbbbbbp','pbbbWWWWWbbbbbbWWWWWbbbbbbbp',
    'pbbbbbbbbbbbbbbbbbbbbbbbbbbbbp','pbbbbbbbDDDDDDDDDDbbbbbbbbbp','pbbbbbbbDDDDDDDDDDbbbbbbbbbp',
    'pbbbbbbbDDDDDDDDDDbbbbbbbbbp','pbbbbbbbDDDDDDDDDDbbbbbbbbbp','pbbbbbbbDDDDDDDDDDbbbbbbbbbp',
    'pbbbbbbbDDDDDDDDDDbbbbbbbbbp','pppppppppppppppppppppppppppppppp','KKKKKKKKKKKKKKKKKKKKKKKKKKKKKKKK',
    '................................','................................','................................','................................',
    '................................','................................',
]
S('building/station_entrance', ENT, {'p': HEX['panel'], 'K': HEX['ink'], 'n': HEX['neon'], 'b': HEX['block'], 'W': HEX['paper'], 'D': HEX['grey']})
PLAT = ['.' * 48] * 4 + ['g' * 48, 'g' * 48, 'y' * 48, 'K' * 48, 't' * 48, 't' * 48, 'K' * 48, 'r' * 48, 'r' * 48, 'K' * 48, 'r' * 48, 'r' * 48]
S('building/station_platform', PLAT, {'g': HEX['grey'], 'y': HEX['yellow'], 'K': HEX['ink'], 't': HEX['track'], 'r': HEX['road']})
PILLAR = ['..gggggggg..','..gGGGGGGg..'] + ['..gGggggGg..'] * 6 + ['..gnnnnnng..','..gnnnnnng..'] + ['..gGggggGg..'] * 18 + ['..gggggggg..','..KKKKKKKK..']
S('building/station_pillar', PILLAR, {'g': HEX['grey'], 'G': HEX['paperdim'], 'n': HEX['neon'], 'K': HEX['ink']})

# ---------------- streetlight neon master (24x56) + bus shelter/sign ----------------
SL = []
for i in range(56):
    row = ['.'] * 24
    if i < 10:
        cx = 12
        import math
        for yy in range(10):
            for xx in range(24):
                d = ((xx - cx) ** 2) / 3.0 + ((yy - 5) ** 2)
                if d < 4: row[xx] = 'W'
                elif d < 10 and row[xx] == '.': row[xx] = 'y'
                elif d < 20 and row[xx] == '.': row[xx] = 'o'
        SL.append(''.join(row)); continue
    if i in (10, 11):
        for c in range(9, 16): row[c] = 'K'
    if i >= 12:
        row[11] = 'g'; row[12] = 'g'
    if i >= 52:
        for c in range(9, 16): row[c] = 'K'
    SL.append(''.join(row))
S('prop/streetlight_neon', SL, {'W': HEX['paper'], 'y': HEX['yellow'], 'o': HEX['orange'], 'K': HEX['ink'], 'g': HEX['grey']})
SHELTER = [
    '................................','..KKKKKKKKKKKKKKKKKKKKKKKKKKKK..','.KppppppppppppppppppppppppppppK.',
    '.KpnnnnnnnnnnnnnnnnnnnnnnnnnnpK.','.KppppppppppppppppppppppppppppK.','.KppppppppppppppppppppppppppppK.',
    '.Kp..........................pK.','.Kp..........................pK.','.Kp..........................pK.',
    '.Kp..........................pK.','.Kp..........................pK.','.Kp....tttttttttttttt....pK...'.replace('pK...','pK..'),
    '.Kp....tttttttttttttt....pK...','..K....KKKKKKKKKKKKKK....K....','..K......................K....',
    '..K......................K....','..KK....................KK....','................................',
    '................................','................................','................................','................................',
    '................................','................................',
]
S('prop/bus_shelter', SHELTER, {'K': HEX['ink'], 'p': HEX['panel'], 'n': HEX['neon'], 't': HEX['tan']})
BSIGN = ['..KKKK..','..KnnK..','..KnnK..','..KKKK..','...KK...','...KK...','...KK...','...KK...','...KK...','...KK...','...KK...','...KK...','...KK...','...KK...','...KK...','...KK...','...KK...','...KK...','...KK...','...KK...','...KK...','...KK...','..KKKK..','..KKKK..']
S('prop/bus_sign', BSIGN, {'K': HEX['ink'], 'n': HEX['neon']})

json.dump(REG, open(os.path.join(HERE, 'stage5a.json'), 'w'), indent=1)
print('stage5a sprites:', len(REG))
