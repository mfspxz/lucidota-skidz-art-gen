#!/usr/bin/env python3
"""Stage 2 — outfit sets (std + player bodies, 4-dir x 2f) and animal masks (dirs x sizes)."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from core import *

REG = []
HERE = os.path.dirname(os.path.abspath(__file__))

def directions(name, f0, pal, px, base, side_patches):
    """Emit down_1, up_0/1, left_0/1, right_0/1 for a front grid f0 (down_0 emitted by caller)."""
    head_rows = 10 if base == 'PLAYER' else 7
    leg = (20, 30) if base == 'PLAYER' else (15, 23)
    if base == 'PLAYER':
        f1 = patched(f0, PLAYER_F1_PATCH)
        s0 = patched(SIDE_PLAYER, side_patches)
        s1 = patched(SIDE_PLAYER_F1, side_patches)
    else:
        f1 = stride(f0, *leg)
        s0 = patched(SIDE, side_patches)
        s1 = patched(SIDE_F1, side_patches)
    save_sprite(name + '_down_1', f1, pal, px, REG)
    save_sprite(name + '_up_0', back_view(f0, head_rows), pal, px, REG)
    save_sprite(name + '_up_1', back_view(f1, head_rows), pal, px, REG)
    save_sprite(name + '_left_0', s0, pal, px, REG)
    save_sprite(name + '_left_1', s1, pal, px, REG)
    save_sprite(name + '_right_0', mirror_rows(s0), pal, px, REG)
    save_sprite(name + '_right_1', mirror_rows(s1), pal, px, REG)

APRON_P = {12:'....ttTTTWWWWWWTTTtt....',13:'....ttTTTWWWWWWTTTtt....',14:'....ttTTTWWWWWWTTTtt....',15:'....ttTTTWWWWWWTTTtt....',16:'....ssTTTWWWWWWTTTss....'}
VEST_P = {13:'....ttWWWWWWWWWWWWtt....'}
VEST_S = {10:'...tWWWWTTTT....',11:'...tWWWWATTT....'}
APRON = {9:'..ttTTWWWWTTtt..',10:'..ttTTWWWWTTtt..',11:'..ttTTWWWWTTtt..',12:'..ttTTWWWWTTtt..',13:'..s.TTWWWWTT.s..'}
APRON_SIDE = {10:'...tWWWWTTTT....',11:'...tWWWWATTT....',12:'...tWWWWTTTT....'}

# set name -> (pal, std patches, player patches, side patches)
OUTFITS = {
    'street_default_a': ({'h':'panel','s':'paper','T':'olive','t':'panel','A':'paperdim','L':'block','B':'ink'}, {}, {}, {}),
    'street_default_b': ({'h':'ink','s':'paper','T':'block','t':'panel','A':'neon','L':'panel','B':'ink'}, {}, {}, {}),
    'street_default_c': ({'h':'grey','s':'paperdim','T':'tan','t':'paperdim','A':'pink','L':'ink','B':'ink'}, {}, {}, {}),
    'street_default_d': ({'h':'tan','s':'paper','T':'magenta','t':'pink','A':'paper','L':'block','B':'ink'}, {}, {}, {}),
    'pig_uniform': ({'h':'yellow','s':'paper','T':'block','t':'panel','A':'paper','L':'pink','B':'ink'}, {}, {}, {}),
    'dealer_colours_a': ({'h':'magenta','s':'paper','T':'panel','t':'ink','A':'magenta','L':'block','B':'ink'}, {}, {}, {}),
    'dealer_colours_b': ({'h':'green','s':'paperdim','T':'panel','t':'ink','A':'green','L':'block','B':'ink'}, {}, {}, {}),
    'dealer_colours_c': ({'h':'neon','s':'paper','T':'panel','t':'ink','A':'neon','L':'block','B':'ink'}, {}, {}, {}),
    'vendor_apron': ({'h':'orange','s':'paper','T':'grey','t':'panel','A':'paperdim','L':'block','B':'ink'}, APRON, APRON_P, APRON_SIDE),
    'outreach_hivis': ({'h':'orange','s':'paper','T':'yellow','t':'orange','A':'panel','L':'panel','B':'ink','D':'tan'},
                       {10:'..ttWWWWWWWWtt..',12:'..ttTTTTTTTTDD..'}, VEST_P, VEST_S),
    'security_uniform': ({'h':'ink','s':'paper','T':'ink','t':'panel','A':'paper','L':'ink','B':'ink','N':'neon'},
                         {3:'...hhhhhhhhhh...',4:'....ssKssKsN....'},
                         {4:'......hhhhhhhhhhhh......',6:'.......ssKssssKsN.......'}, {4:'...ssKssssNs....'}),
    'medical_scrubs': ({'h':'grey','s':'paper','T':'greendim','t':'green','A':'paper','L':'panel','B':'ink'},
                       {5:'....ssWWWWss....'}, {7:'.......ssWWWWWWss.......'}, {}),
    'construction_hivis': ({'h':'yellow','s':'paper','T':'yellow','t':'orange','A':'panel','L':'panel','B':'ink'},
                           {3:'...hhhhhhhhhh...',10:'..ttWWWWWWWWtt..'},
                           {3:'......hhhhhhhhhhhh......',13:'....ttWWWWWWWWWWWWtt....'}, {2:'...hhhhhhhhhh...'}),
    'suit': ({'h':'ink','s':'paper','T':'panel','t':'ink','A':'magenta','L':'ink','B':'ink'}, {}, {}, {}),
    'fan_jersey': ({'h':'ink','s':'paper','T':'green','t':'greendim','A':'paper','L':'ink','B':'ink'},
                   {10:'..ttWWWWWWWWtt..'}, VEST_P, VEST_S),
    'rain_poncho': ({'h':'yellow','s':'paper','T':'yellow','t':'orange','A':'paper','L':'panel','B':'ink'},
                    {3:'...hhhhhhhhhh...'}, {4:'......hhhhhhhhhhhh......'}, {2:'...hhhhhhhhhh...'}),
    'wet_set': ({'h':'panel','s':'paperdim','T':'panel','t':'ink','A':'grey','L':'ink','B':'ink'}, {}, {}, {}),
    'winter_set': ({'h':'danger','P':'paper','s':'paper','T':'paperdim','t':'grey','A':'pink','L':'panel','B':'ink'},
                   {0:'.......PP.......',7:'...AAAAAAAAAA...'}, {0:'..........PP............',9:'.........AAAAAA.........'}, {0:'......PP........'}),
    'night_set': ({'h':'paperdim','s':'paperdim','T':'paperdim','t':'grey','A':'neon','L':'paperdim','B':'pinkhot'}, {}, {}, {}),
    'injured_set': ({'h':'grey','s':'paper','T':'olive','t':'panel','A':'paperdim','L':'block','B':'ink'},
                    {2:'....hhhWWWhh....',12:'..ttTTWWWWTTtt..'},
                    {3:'.......hhWWWWWWhh.......',14:'....ttTTTWWWWWWTTTtt....'}, {}),
    'fleeing_set': ({'h':'tan','s':'paper','T':'orange','t':'tan','A':'paper','L':'panel','B':'ink'},
                    {6:'.....ssKKss.....',10:'.tttTTTTTTTTttt.'}, {12:'..ttTTTTTTTTTTTTTTTTtt..'}, {}),
}
for setname, (pal_d, sp, pp, sidep) in OUTFITS.items():
    pal = std_pal(pal_d)
    f0 = patched(STD, sp)
    save_sprite(f'outfit/{setname}_std_down_0', f0, pal, 4, REG)
    directions(f'outfit/{setname}_std', f0, pal, 4, 'STD', sidep)
    f0p = patched(PLAYER, pp)
    save_sprite(f'outfit/{setname}_player_down_0', f0p, pal, 4, REG)
    directions(f'outfit/{setname}_player', f0p, pal, 4, 'PLAYER', sidep)

# --- animal masks: front (batch G grids), back (face detail -> body char), side (profile) ---
BLANK = ['................'] * 24
MASKS = {
    'pig': ({'h':'pinkhot','P':'pinkhot','s':'pinkhot','N':'pink'},
            {1:'...P.hhhhhh.P...',2:'...PhhhhhhhhP...',3:'....ssssssss....',4:'....ssssssss....',5:'....sNKNNKNs....'},
            {1:'.....hhhhhh.....',2:'....hhhhhhhh....',3:'....ssssssss....',4:'..NNssssss......',5:'..NNNsssss......'}, 's'),
    'pigeon': ({'h':'grey','s':'grey','O':'orange'},
               {1:'.....hhhhhh.....',2:'....hhhhhhhh....',3:'....hhsssshh....',4:'....ssOOOsss....',5:'.....ssssss.....'},
               {1:'.....hhhhhh.....',2:'....hhhhhhhh....',3:'....hhsssshh....',4:'..OOssssss......',5:'.....ssssss.....'}, 's'),
    'rat': ({'P':'grey','s':'grey','N':'pink'},
            {1:'...P......P.....',2:'...PPssssPP.....',3:'....ssssssss....',4:'....sKssssKs....',5:'.....ssssss.....'},
            {1:'...P............',2:'...PPssssPP.....',3:'....ssssssss....',4:'....sKssssss....',5:'.....ssssss.....'}, 's'),
    'skull': ({'h':'paper'},
              {1:'.....hhhhhh.....',2:'....hhhhhhhh....',3:'....hhhhhhhh....',4:'....hKKhhKKh....',5:'.....hhhhhh.....',6:'.....hKhKhh.....'},
              {1:'.....hhhhhh.....',2:'....hhhhhhhh....',3:'....hhhhhhhh....',4:'....hKsssssh....',5:'.....ssssss.....',6:'.....hKhKhh.....'}, 'h'),
    'devil': ({'H':'yellow','h':'danger','s':'danger'},
              {0:'...H........H...',1:'...HHhhhhhhHH...',2:'....hhhhhhhh....',3:'....hhhhhhhh....',4:'....hKssssKsh...',5:'.....ssssss.....'},
              {0:'...H............',1:'...HHhhhhhh.....',2:'....hhhhhhhh....',3:'....hhhhhhhh....',4:'....hKssssss....',5:'.....ssssss.....'}, 's'),
    'cat': ({'H':'ink','s':'paperdim','N':'pink'},
            {1:'...H......H.....',2:'...HHssssHH.....',3:'....ssssssss....',4:'....sKssssKs....',5:'.....ssNNss.....'},
            {1:'...H............',2:'...HHssssss.....',3:'....ssssssss....',4:'....sKssssss....',5:'.....NNssss.....'}, 's'),
}
def mask_back(front, face_ch):
    return [''.join(face_ch if ch in ('K', 'N', 'O') else ch for ch in r) for r in front]
def to_player_canvas(grid):
    canvas = ['........................'] * 32
    for i, row in enumerate(grid):
        if i + 1 >= 32: break
        canvas[i + 1] = '....' + row.ljust(16, '.') + '....'
    return canvas
for mname, (pal_d, fp, sp, face_ch) in MASKS.items():
    pal = std_pal(pal_d)
    front = patched(BLANK, fp)
    back = mask_back(front, face_ch)
    side = patched(BLANK, sp)
    save_sprite(f'mask/{mname}_down', front, pal, 4, REG)
    save_sprite(f'mask/{mname}_up', back, pal, 4, REG)
    save_sprite(f'mask/{mname}_left', side, pal, 4, REG)
    save_sprite(f'mask/{mname}_right', mirror_rows(side), pal, 4, REG)
    save_sprite(f'mask/{mname}_player_down', to_player_canvas(front), pal, 4, REG)
    save_sprite(f'mask/{mname}_player_up', to_player_canvas(back), pal, 4, REG)
    save_sprite(f'mask/{mname}_player_left', to_player_canvas(side), pal, 4, REG)
    save_sprite(f'mask/{mname}_player_right', to_player_canvas(mirror_rows(side)), pal, 4, REG)

json.dump(REG, open(os.path.join(HERE, 'stage2.json'), 'w'), indent=1)
print('stage2 sprites:', len(REG))
