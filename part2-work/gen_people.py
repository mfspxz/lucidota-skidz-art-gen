#!/usr/bin/env python3
"""Stage 1 — people: directions, walk frames, poses, ghost, portraits, colourways."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from core import *

REG = []
PIG = {1: '...P.hhhhhh.P...', 2: '...PhhhhhhhhP...', 5: '....sNKNNKNs....'}
PIGPAL = {'s': 'pinkhot', 'P': 'pinkhot', 'N': 'pink', 'B': 'ink'}
def pig(o): 
    d = dict(PIGPAL); d.update(o); return d

# name -> dict(base, patches, pal, px, side, side_f1, back_x)
ARCH = {}
def A(name, pal, patches=None, base='STD', px=4, side=None, side_f1=None, back_x=False):
    ARCH[name] = dict(pal=pal, patches=patches or {}, base=base, px=px,
                      side=side or {}, side_f1=side_f1, back_x=back_x)

# --- proof cast ---
A('people/neighbour', {'h':'grey','s':'paper','T':'olive','t':'panel','A':'paperdim','L':'block','B':'ink'})
A('people/dealer', {'h':'panel','s':'paperdim','T':'panel','t':'ink','A':'green','L':'block','B':'ink'})
A('people/eileen', {'h':'danger','s':'paper','T':'yellow','t':'orange','A':'pink','L':'neon','B':'ink'},
  side={4:'...ssKssssssh...',5:'...ssssssssh....',6:'....ssssssh.....'})
A('people/punk', {'h':'ink','s':'paper','T':'ink','t':'panel','A':'green','L':'panel','B':'ink','P':'pink'},
  patches={0:'.......PP.......',1:'......KPPK......',2:'....sssPPsss....',3:'....ssssssss....'},
  side={0:'......PP........',1:'.....hPPPP......'})
A('people/outreach', {'h':'orange','s':'paper','T':'yellow','t':'orange','A':'panel','L':'panel','B':'ink','D':'tan'},
  patches={10:'..ttWWWWWWWWtt..',12:'..ttTTTTTTTTDD..'})
PIG_SIDE = {1:'.....hhhhhhP....', 4:'..NNssssss......', 5:'..NNNsssss......'}
A('enemy/cop_street', pig({'h':'yellow','T':'block','t':'panel','A':'paper','L':'pink'}),
  patches=PIG, side=PIG_SIDE)
# --- pigs (batch B) ---
A('enemy/pigcop_legacy', pig({'h':'yellow','T':'panel','t':'ink','A':'paper','L':'pink'}), patches=PIG, side=PIG_SIDE)
A('enemy/train_pig', pig({'h':'neon','T':'block','t':'panel','A':'neon','L':'pink'}), patches=PIG, side=PIG_SIDE)
A('enemy/skypig', pig({'h':'magenta','T':'block','t':'panel','A':'paper','L':'block'}),
  patches={**PIG, 10:'..ttNNNNNNNNtt..'}, side={**PIG_SIDE, 10:'...tTTTNNNNN....'})
A('enemy/greenpig', pig({'h':'greendim','T':'olive','t':'greendim','A':'yellow','L':'pink'}), patches=PIG, side=PIG_SIDE)
A('enemy/mallpig', pig({'h':'grey','T':'grey','t':'panel','A':'paper','L':'block'}), patches=PIG, side=PIG_SIDE)
A('enemy/biipig', pig({'h':'paper','T':'paperdim','t':'grey','A':'danger','L':'block','D':'tan'}),
  patches={**PIG, 12:'..ttTTTTTTTTDD..'}, side={**PIG_SIDE, 12:'...sTTTTTTTTDD..'})
A('enemy/rcmpig', pig({'h':'tan','T':'block','t':'panel','A':'tan','L':'pink'}), patches=PIG, side=PIG_SIDE)
A('enemy/swatpig', pig({'h':'ink','T':'ink','t':'block','A':'danger','L':'ink'}),
  patches={**PIG, 4:'....KKKKKKKK....',7:'.TTTTTTTTTTTTTT.',8:'.TTTTTTTTTTTTTT.'},
  side={**PIG_SIDE, 7:'...TTTTTTTTTT...',8:'...TTTTTTTTTT...'})
A('enemy/undercover_pig', pig({'h':'grey','T':'olive','t':'panel','A':'paperdim','L':'block'}), patches=PIG, side=PIG_SIDE)
A('enemy/inbro_suit_pig', pig({'h':'ink','T':'panel','t':'ink','A':'magenta','L':'ink'}), patches=PIG, side=PIG_SIDE)
# --- chauvinist pigs ---
A('enemy/chauv_skid', {'h':'grey','s':'paper','T':'paperdim','t':'grey','A':'olive','L':'panel','B':'ink'},
  patches={12:'.TTTTTTTTTTTTTT.',13:'.TTTTTTTTTTTTTT.'})
A('enemy/chauv_construction', {'h':'yellow','s':'paper','T':'yellow','t':'orange','A':'panel','L':'panel','B':'ink'},
  patches={3:'...hhhhhhhhhh...',10:'..ttWWWWWWWWtt..'}, side={2:'...hhhhhhhhhh...'})
A('enemy/chauv_suit', {'h':'ink','s':'paper','T':'panel','t':'ink','A':'magenta','L':'ink','B':'ink'})
A('enemy/chauv_fan', {'h':'ink','s':'paper','T':'green','t':'greendim','A':'paper','L':'ink','B':'ink'},
  patches={10:'..ttWWWWWWWWtt..'})
A('enemy/chauv_lizard', {'h':'tan','s':'paper','T':'tan','t':'paperdim','A':'yellow','L':'paper','B':'ink'},
  patches={9:'..ttTTTssTTTtt..',10:'..ttTTTssTTTtt..',11:'..ttTTTssTTTtt..'})
CANE = {i: '.X..............' for i in range(10, 22)}
A('enemy/chauv_oldman', {'h':'grey','s':'paper','T':'tan','t':'paperdim','A':'grey','L':'panel','B':'ink','X':'grey'},
  patches={i: ('..............X.' ) for i in range(10, 22)}, side=CANE)
# --- street life / crowd (batch B) ---
A('people/streetlife_blanket', {'h':'panel','s':'paperdim','T':'tan','t':'paperdim','A':'grey','L':'tan','B':'ink'},
  patches={15:'....TTTTTTTT....',16:'....TTTTTTTT....'})
A('people/sro_resident', {'h':'grey','s':'paperdim','T':'paperdim','t':'grey','A':'paper','L':'paperdim','B':'pinkhot','P':'pink'},
  patches={14:'...PPPPPPPPPP...'})
APRON = {9:'..ttTTWWWWTTtt..',10:'..ttTTWWWWTTtt..',11:'..ttTTWWWWTTtt..',12:'..ttTTWWWWTTtt..',13:'..s.TTWWWWTT.s..'}
APRON_SIDE = {10:'...tWWWWTTTT....',11:'...tWWWWATTT....',12:'...tWWWWTTTT....'}
A('people/vendor_stall', {'h':'orange','s':'paper','T':'grey','t':'panel','A':'paperdim','L':'block','B':'ink'},
  patches=APRON, side=APRON_SIDE)
A('people/vendor_bike', {'h':'neon','s':'paper','T':'grey','t':'panel','A':'paperdim','L':'block','B':'ink'},
  patches=APRON, side=APRON_SIDE)
A('people/security', {'h':'ink','s':'paper','T':'ink','t':'panel','A':'paper','L':'ink','B':'ink','N':'neon'},
  patches={3:'...hhhhhhhhhh...',4:'....ssKssKsN....'}, side={4:'...ssKssssNs....'})
BPACK = {8:'....TTTTTTTTXX..',9:'....TTTTTTTTXX..',10:'...tTTTTTTTTXX..',11:'...tTTTTTTTTXX..',12:'...tTTTTTTTTXX..',13:'...sTTTTTTTTXX..'}
A('people/courier', {'h':'neon','s':'paper','T':'block','t':'panel','A':'neon','L':'panel','B':'ink','X':'pinkhot'},
  patches={i: '..XXTTTTTTTTXX..' for i in range(8, 14)}, side=BPACK, back_x=True)
A('people/peer', {'h':'grey','s':'paper','T':'yellow','t':'orange','A':'panel','L':'panel','B':'ink','X':'tan','D':'paper'},
  patches={**{i: '..XXTTTTTTTTXX..' for i in range(8, 14)}, 10:'..ttWWWWWWWWtt..'}, side=BPACK, back_x=True)
A('people/pedestrian_a', {'h':'tan','s':'paper','T':'magenta','t':'pink','A':'paper','L':'panel','B':'ink'})
A('people/pedestrian_b', {'h':'paper','s':'tan','T':'neon','t':'greendim','A':'ink','L':'block','B':'ink'})
A('people/dealer_court', {'h':'grey','s':'paper','T':'panel','t':'ink','A':'magenta','L':'ink','B':'ink'})
GRANDMA_SKIRT = {15:'....TTTTTTTT....',16:'....TTTTTTTTTT...',17:'...TTTTTTTTTT...',18:'....TTTTTTTT....',19:'....ss....ss....',20:'....ss....ss....',21:'....ss....ss....'}
A('people/grandma', {'h':'grey','G':'grey','s':'paper','T':'magenta','t':'pink','A':'paper','L':'magenta','B':'ink'},
  patches={0:'.......GG.......', **GRANDMA_SKIRT},
  side={0:'...........G....',15:'....TTTTTT......',16:'....TTTTTT......',17:'....TTTTTT......',18:'....TTTTTT......',19:'.....sss........',20:'.....sss........',21:'.....sss........'},
  side_f1={0:'...........G....',15:'....TTTTTT......',16:'....TTTTTT......',17:'....TTTTTT......',18:'....TTTTTT......',19:'....sss.........',20:'....sss.........',21:'...sss..........'})
A('people/scully', {'h':'danger','s':'paper','T':'panel','t':'ink','A':'yellow','L':'ink','B':'ink'},
  patches={4:'....hsKssKsh....',5:'....hssssssh....',10:'..ttTTWWWWTTtt..'},
  side={4:'...ssKssssssh...',5:'...ssssssssh....',6:'....ssssssh.....'})
A('people/dealer_colours_a', {'h':'magenta','s':'paper','T':'panel','t':'ink','A':'magenta','L':'block','B':'ink'})
A('people/dealer_colours_b', {'h':'green','s':'paperdim','T':'panel','t':'ink','A':'green','L':'block','B':'ink'})
A('people/dealer_colours_c', {'h':'neon','s':'paper','T':'panel','t':'ink','A':'neon','L':'block','B':'ink'})
# --- batch G people ---
A('people/kid', {'h':'yellow','s':'paper','T':'neon','t':'greendim','A':'pink','L':'orange','B':'ink'}, px=3)
A('people/bus_driver', {'h':'panel','s':'paper','T':'block','t':'panel','A':'neon','L':'ink','B':'ink'},
  patches={3:'...hhhhhhhhhh...'}, side={2:'...hhhhhhhhhh...'})
A('people/musician', {'h':'tan','s':'paper','T':'magenta','t':'pink','A':'yellow','L':'panel','B':'ink','D':'tan'},
  patches={13:'..s.TTTTTTTDDD..',14:'...KKKKKKKDDD...',15:'....LLL..DDD....',16:'....LLL..DDD....'},
  side={13:'...sTTTTTTTTDD..',14:'....KKKKKKK.DD..',15:'.....LLLLL..DD..',16:'.....LLLLL..DD..'})
A('people/paramedic', {'h':'danger','s':'paper','T':'block','t':'panel','A':'danger','L':'panel','B':'ink','D':'danger'},
  patches={12:'............DD..',13:'............DD..'}, side={12:'............DD..',13:'............DD..'})
A('people/construction_civil', {'h':'yellow','s':'paper','T':'yellow','t':'orange','A':'panel','L':'panel','B':'ink'},
  patches={3:'...hhhhhhhhhh...',10:'..ttWWWWWWWWtt..'}, side={2:'...hhhhhhhhhh...'})
A('people/chef', {'h':'paper','s':'paper','T':'paper','t':'paperdim','A':'danger','L':'panel','B':'ink'},
  patches={0:'.....hhhhhh.....',1:'....hhhhhhhh....',2:'....hhhhhhhh....',9:'..ttTTWWWWTTtt..',10:'..ttTTWWWWTTtt..',11:'..ttTTWWWWTTtt..',12:'..ttTTWWWWTTtt..'},
  side={**APRON_SIDE, 0:'.....hhhhhh.....', 2:'....hhhhhhhh....'})
A('people/janitor', {'h':'grey','s':'paperdim','T':'grey','t':'panel','A':'neon','L':'panel','B':'ink'})
A('people/tourist', {'h':'yellow','s':'paper','T':'pinkhot','t':'pink','A':'paper','L':'tan','B':'ink'},
  patches={3:'...hhhhhhhhhh...',11:'..ttTTTKKKTTtt..'}, side={2:'...hhhhhhhhhh...',11:'...tTTKKKATT....'})
A('people/shopper', {'h':'magenta','s':'paper','T':'neon','t':'greendim','A':'yellow','L':'block','B':'ink','D':'tan'},
  patches={13:'..D.TTTTTTTT.D..'}, side={13:'...sTTTTTTTT.D..',14:'....KKKKKKK..D..'})
A('people/rocker', {'h':'ink','P':'grey','s':'paper','T':'ink','t':'panel','A':'danger','L':'ink','B':'ink'},
  patches={0:'.......PP.......',1:'......PPPP......'}, side={0:'......PP........',1:'.....PPPPP......'})
A('people/hobo_warmage', {'h':'tan','s':'paper','T':'olive','t':'tan','A':'magenta','L':'panel','B':'ink','D':'pinkhot'},
  patches={1:'.....hThThh.....',9:'..ttTDTDTTDTtt..',10:'..ttDTTTATTTtt..',11:'..ttTTDADTTTtt..',12:'..ttTDTTTTDTtt..'})

HAVE_F1 = {'people/neighbour','people/dealer','people/eileen','people/punk','people/outreach','enemy/cop_street','people/grandma','people/player_skid'}

def front(a):
    base = PLAYER if a['base'] == 'PLAYER' else STD
    return patched(base, a['patches'])

def gen_directions(name, a):
    pal = std_pal(a['pal'])
    px = a['px']
    f0 = front(a)
    head_rows = 10 if a['base'] == 'PLAYER' else 7
    leg_top, leg_bot = (20, 30) if a['base'] == 'PLAYER' else (15, 23)
    if a['base'] == 'PLAYER':
        f1 = patched(PLAYER, {**a['patches'], **PLAYER_F1_PATCH})
    else:
        f1 = stride(f0, leg_top, leg_bot)
    stem = name  # e.g. people/dealer
    def exists(n):
        return os.path.exists(os.path.join(PNG, n.replace('/', '_') + '.png'))
    if name not in HAVE_F1 and not exists(stem + '_down_1'):
        save_sprite(stem + '_down_1', f1, pal, px, REG)
    up0 = back_view(f0, head_rows)
    up1 = back_view(f1, head_rows)
    if a.get('back_x'):
        def bx(g):
            out = []
            for i, row in enumerate(g):
                if 8 <= i <= 13:
                    cells = list(row)
                    for ci in range(5, 11):
                        if cells[ci] != '.':
                            cells[ci] = 'X'
                    row = ''.join(cells)
                out.append(row)
            return out
        up0, up1 = bx(up0), bx(up1)
    if not exists(stem + '_up_0'):
        save_sprite(stem + '_up_0', up0, pal, px, REG)
    if not exists(stem + '_up_1'):
        save_sprite(stem + '_up_1', up1, pal, px, REG)
    if a['base'] == 'PLAYER':
        s0 = patched(SIDE_PLAYER, a['side'])
        s1 = patched(SIDE_PLAYER_F1, a['side'])
    else:
        s0 = patched(SIDE, a['side'])
        s1 = patched(a['side_f1'] and SIDE or SIDE_F1, a['side_f1'] or a['side'])
        if a['side_f1']:
            s1 = patched(SIDE_F1, a['side_f1'])
    if not exists(stem + '_left_0'):
        save_sprite(stem + '_left_0', s0, pal, px, REG)
    if not exists(stem + '_left_1'):
        save_sprite(stem + '_left_1', s1, pal, px, REG)
    if not exists(stem + '_right_0'):
        save_sprite(stem + '_right_0', mirror_rows(s0), pal, px, REG)
    if not exists(stem + '_right_1'):
        save_sprite(stem + '_right_1', mirror_rows(s1), pal, px, REG)

# player + rival (PLAYER base)
A('people/player_skid', {'h':'pink','s':'paper','T':'paperdim','t':'grey','A':'pink','L':'block','B':'ink'}, base='PLAYER')
A('people/rival', {'h':'ink','s':'paper','T':'block','t':'ink','A':'magenta','L':'ink','B':'ink'}, base='PLAYER')

for name, a in ARCH.items():
    gen_directions(name, a)

# neighbour colourways b/c/d — full direction sets, shared grids
NB = {
    'people/neighbour_b': {'h':'panel','s':'paper','T':'tan','t':'paperdim','A':'neon','L':'panel','B':'ink'},
    'people/neighbour_c': {'h':'tan','s':'paperdim','T':'block','t':'panel','A':'yellow','L':'ink','B':'ink'},
    'people/neighbour_d': {'h':'ink','s':'paper','T':'magenta','t':'pink','A':'paper','L':'block','B':'ink'},
}
for name, pal in NB.items():
    a = dict(pal=pal, patches={}, base='STD', px=4, side={}, side_f1=None, back_x=False)
    # down_0/down_1 don't exist for variants: emit them too
    save_sprite(name + '_down_0', STD, std_pal(pal), 4, REG)
    save_sprite(name + '_down_1', stride(STD, 15, 23), std_pal(pal), 4, REG)
    gen_directions(name, a)

# --- poses: seated / riding / sleeping ---
def pose(name, grid, pal, px=4):
    save_sprite(name, grid, pal, px, REG)
pose('people/vendor_stall_seated', patched(front(ARCH['people/vendor_stall']), SEATED_PATCH), std_pal(ARCH['people/vendor_stall']['pal']))
_mus = front(ARCH['people/musician'])
_mus = patched(_mus, SEATED_PATCH)
_mus = patched(_mus, {15: '....LLL..DDD....', 16: '....LLL..DDD....'})
pose('people/musician_seated', _mus, std_pal(ARCH['people/musician']['pal']))
pose('people/bus_driver_seated', patched(front(ARCH['people/bus_driver']), SEATED_PATCH), std_pal(ARCH['people/bus_driver']['pal']))
PLAYER_SEATED = {
    20: '..LLLLLLL..LLLLLLL......', 21: '..LLLLLLL..LLLLLLL......',
    22: '...LLLLL....LLLLL.......', 23: '...LLLLL....LLLLL.......',
    24: '...LLLLL....LLLLL.......', 25: '...BBBBB....BBBBB.......',
    26: '...BBBBB....BBBBB.......', 27: '........................',
    28: '........................', 29: '........................',
    30: '........................',
}
pose('people/player_skid_seated', patched(PLAYER, PLAYER_SEATED), std_pal(ARCH['people/player_skid']['pal']))
PLAYER_RIDING = {
    20: '...LLLLL......LLLLL.....', 21: '..LLLLL........LLLLL....',
    22: '..LLLL..........LLLL....', 23: '..LLL..........LLL......',
    24: '..LL............LL......', 25: '.BBB............BBB.....',
    26: '.BBB............BBB.....', 27: '........................',
    28: '........................', 29: '........................',
    30: '........................',
}
pose('people/player_skid_riding', patched(PLAYER, PLAYER_RIDING), std_pal(ARCH['people/player_skid']['pal']))
pose('people/courier_riding', patched(front(ARCH['people/courier']), RIDING_PATCH), std_pal(ARCH['people/courier']['pal']))
SLEEPER_PLAYER = [
    "........................",
    ".hhssss.................",
    ".hhssssTTTTTTTTTTTTTT...",
    "..TTTTTTTTTTTTTTTTTTBB..",
    "..TTTTTTTTTTTTTTTTTTBB..",
    "........................",
    "........................",
    "........................",
]
pose('people/player_skid_sleeping', SLEEPER_PLAYER, std_pal(ARCH['people/player_skid']['pal']))

# --- ghost: player silhouette, paper, 4-dir, no walk ---
def ghostify(rows):
    return [''.join('K' if ch == 'K' else ('G' if ch != '.' else '.') for ch in r) for r in rows]
GPAL = {'G': HEX['paper'], 'K': HEX['ink']}
save_sprite('people/ghost_down', ghostify(PLAYER), GPAL, 4, REG)
save_sprite('people/ghost_up', ghostify(back_view(PLAYER, 10)), GPAL, 4, REG)
save_sprite('people/ghost_left', ghostify(SIDE_PLAYER), GPAL, 4, REG)
save_sprite('people/ghost_right', ghostify(mirror_rows(SIDE_PLAYER)), GPAL, 4, REG)

# --- portraits: PORTRAIT template 12x12 @px8 ---
PORTRAIT = [
    '............','..hhhhhhhh..','.hhhhhhhhhh.','.hhsssssshh.','.hssssssssh.',
    '.hssKssKssh.','..ssssssss..','...ssssss...','..TTTTTTTT..','.TTTTTTTTTT.',
    '.TTTTTTTTTT.','TTTTTTTTTTTT',
]
PIG_SNOUT = {1: '..PhhhhhhP..', 5: '.hsNKNNKNsh.'}
PORTS = {
    'portrait/neighbour': ({'h':'grey','s':'paper','T':'olive'}, None),
    'portrait/dealer': ({'h':'panel','s':'paperdim','T':'panel'}, None),
    'portrait/punk': ({'h':'ink','s':'paper','T':'ink'}, {0:'.....PP.....',1:'....KPPK....'}),
    'portrait/outreach': ({'h':'orange','s':'paper','T':'yellow'}, None),
    'portrait/vendor': ({'h':'orange','s':'paper','T':'grey'}, None),
    'portrait/security': ({'h':'ink','s':'paper','T':'ink'}, None),
    'portrait/sro_resident': ({'h':'grey','s':'paperdim','T':'paperdim'}, None),
    'portrait/musician': ({'h':'tan','s':'paper','T':'magenta'}, None),
    'portrait/paramedic': ({'h':'danger','s':'paper','T':'block'}, None),
    'portrait/cop_street': ({'h':'yellow','s':'pinkhot','T':'block','P':'pinkhot','N':'pink'}, PIG_SNOUT),
    'portrait/train_pig': ({'h':'neon','s':'pinkhot','T':'block','P':'pinkhot','N':'pink'}, PIG_SNOUT),
    'portrait/skypig': ({'h':'magenta','s':'pinkhot','T':'block','P':'pinkhot','N':'pink'}, PIG_SNOUT),
    'portrait/mallpig': ({'h':'grey','s':'pinkhot','T':'grey','P':'pinkhot','N':'pink'}, PIG_SNOUT),
    'portrait/biipig': ({'h':'paper','s':'pinkhot','T':'paperdim','P':'pinkhot','N':'pink'}, PIG_SNOUT),
    'portrait/rcmpig': ({'h':'tan','s':'pinkhot','T':'block','P':'pinkhot','N':'pink'}, PIG_SNOUT),
    'portrait/swatpig': ({'h':'ink','s':'pinkhot','T':'ink','P':'pinkhot','N':'pink'}, PIG_SNOUT),
    'portrait/undercover_pig': ({'h':'grey','s':'pinkhot','T':'olive','P':'pinkhot','N':'pink'}, PIG_SNOUT),
    'portrait/inbro_suit_pig': ({'h':'ink','s':'pinkhot','T':'panel','P':'pinkhot','N':'pink'}, PIG_SNOUT),
    'portrait/chauv_suit': ({'h':'ink','s':'paper','T':'panel'}, None),
    'portrait/hobo_warmage': ({'h':'tan','s':'paper','T':'olive'}, None),
}
for name, (pal, patches) in PORTS.items():
    save_sprite(name, patched(PORTRAIT, patches or {}), std_pal(pal), 8, REG)

json.dump(REG, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'stage1.json'), 'w'), indent=1)
print('stage1 sprites:', len(REG))
