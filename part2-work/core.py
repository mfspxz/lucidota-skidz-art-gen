#!/usr/bin/env python3
"""SkidZ art — part 2 core: char-grid sprite construction, transforms, rendering.
Mirrors the run-1 construction law: chunky rect pixels, 21-hex canon only,
rect-run rendering identical in spirit to /tmp/skidz_render.py."""
import json, os
from PIL import Image

OUT = os.path.expanduser("~/workspace/skidz-art-gen")
PNG = os.path.join(OUT, "png")

HEX = {
    'ink': '07060b', 'background': '0b0a10', 'panel': '12101c', 'block': '1b1826',
    'track': '2a2735', 'road': '3f3a4d', 'paper': 'f3ecd9', 'paperdim': 'cfc5a5',
    'pink': 'ff2e9a', 'pinkhot': 'ff5fb4', 'green': '46ff7d', 'greendim': '1fae52',
    'danger': 'ef1e50', 'neon': '28d6dc', 'orange': 'ff941f', 'yellow': 'f5e84a',
    'magenta': 'e927a9', 'grey': '77717b', 'olive': '52634b', 'tan': 'd9a066',
    'contours': 'a8965c',
}
CANON = set(HEX.values())
H2C = {v: k for k, v in HEX.items()}

def render(grid, pal, px, path):
    """grid: list of strings (chars); pal: char->hex. '.'/unknown = transparent."""
    rows = [r for r in grid]
    cols = max(len(r) for r in rows)
    rows = [r.ljust(cols, '.') for r in rows]
    im = Image.new('RGBA', (cols * px, len(rows) * px), (0, 0, 0, 0))
    pxd = im.load()
    for ri, row in enumerate(rows):
        for ci, ch in enumerate(row):
            if ch == '.' or ch not in pal:
                continue
            hx = pal[ch]
            c = tuple(int(hx[i:i + 2], 16) for i in (0, 2, 4)) + (255,)
            for yy in range(ri * px, (ri + 1) * px):
                for xx in range(ci * px, (ci + 1) * px):
                    pxd[xx, yy] = c
    os.makedirs(os.path.dirname(path), exist_ok=True)
    im.save(path)
    return im.size

def render_hexgrid(grid, px, path):
    """grid: list of lists of hex|None (colour space, extracted from PNGs)."""
    h = len(grid); w = len(grid[0])
    im = Image.new('RGBA', (w * px, h * px), (0, 0, 0, 0))
    pxd = im.load()
    for ri, row in enumerate(grid):
        for ci, hx in enumerate(row):
            if hx is None:
                continue
            c = tuple(int(hx[i:i + 2], 16) for i in (0, 2, 4)) + (255,)
            for yy in range(ri * px, (ri + 1) * px):
                for xx in range(ci * px, (ci + 1) * px):
                    pxd[xx, yy] = c
    os.makedirs(os.path.dirname(path), exist_ok=True)
    im.save(path)
    return im.size

def extract_hexgrid(path):
    """PNG -> (cell, grid of hex|None). Cell = largest uniform block size."""
    im = Image.open(path).convert('RGBA')
    w, h = im.size
    pxd = im.load()
    cell = 1
    for c in (8, 6, 4, 3, 2, 1):
        if w % c or h % c:
            continue
        ok = True
        for y in range(0, h, c):
            for x in range(0, w, c):
                v = pxd[x, y]
                for yy in range(y, y + c):
                    for xx in range(x, x + c):
                        if pxd[xx, yy] != v:
                            ok = False; break
                    if not ok: break
                if not ok: break
            if not ok: break
        if ok:
            cell = c; break
    grid = []
    for y in range(0, h, cell):
        row = []
        for x in range(0, w, cell):
            r, g, b, a = pxd[x, y]
            row.append('%02x%02x%02x' % (r, g, b) if a > 0 else None)
        grid.append(row)
    return cell, grid

def mirror_rows(grid):
    return [r[::-1] for r in grid]

def patched(rows, patches):
    out = list(rows)
    for k, v in patches.items():
        out[int(k)] = v
    return out

def save_sprite(name, grid, pal, px, registry):
    """name like 'people/dealer_up_0'. Writes PNG, records in registry list."""
    fname = name.replace('/', '_') + '.png'
    path = os.path.join(PNG, fname)
    size = render(grid, pal, px, path)
    registry.append({'name': name, 'file': path, 'w': size[0], 'h': size[1], 'part': 2})
    return path

def save_hexsprite(name, grid, px, registry):
    fname = name.replace('/', '_') + '.png'
    path = os.path.join(PNG, fname)
    size = render_hexgrid(grid, px, path)
    registry.append({'name': name, 'file': path, 'w': size[0], 'h': size[1], 'part': 2})
    return path

# ---------------------------------------------------------------- templates
STD = [
    "................",
    ".....hhhhhh.....",
    "....hhhhhhhh....",
    "....hssssssh....",
    "....ssKssKss....",
    "....ssssssss....",
    ".....ssssss.....",
    "...TTTTTTTTTT...",
    "..TTTTTTTTTTTT..",
    "..ttTTTTTTTTtt..",
    "..ttTTTTTTTTtt..",
    "..ttTTTAAATTtt..",
    "..ttTTTTTTTTtt..",
    "..s.TTTTTTTT.s..",
    "...KKKKKKKKKK...",
    "....LLL..LLL....",
    "....LLL..LLL....",
    "....LLL..LLL....",
    "....LLL..LLL....",
    "....LLL..LLL....",
    "....LLL..LLL....",
    "....LLL..LLL....",
    "...BBBB..BBBB...",
    "...BBBB..BBBB...",
]
# stride legs applied cell-wise (L/B only) — see stride()
PLAYER = [
    "........hhhhhhhh........",
    ".......hhhhhhhhhh.......",
    ".......hhWhWhhhh.......",
    ".......hhhhhhhhhh.......",
    ".......ssssssssss.......",
    ".......ssssssssss.......",
    ".......ssKssssKss.......",
    ".......ssssssssss.......",
    ".......ssssssssss.......",
    ".........ssssss.........",
    ".....TTTTTTTTTTTTTT.....",
    "....TTTTTTTTTTTTTTTT....",
    "....ttTTTTTTTTTTTTtt....",
    "....ttTTTTTTTTTTTTtt....",
    "....ttTTTTTAAATTTTtt....",
    "....ttTTTTTTTTTTTTtt....",
    "....ttTTTTTTTTTTTTtt....",
    "....ssTTTTTTTTTTTTss....",
    "....ssTTTTTTTTTTTTss....",
    ".....KKKKKKKKKKKKKK.....",
    ".....LLLLLL..LLLLLL.....",
    ".....LLLLLL..LLLLLL.....",
    ".....LLLLLL..LLLLLL.....",
    ".....LLLLLL..LLLLLL.....",
    ".....LLLLLL..LLLLLL.....",
    ".....LLLLLL..LLLLLL.....",
    ".....LLLLLL..LLLLLL.....",
    ".....LLLLLL..LLLLLL.....",
    "....BBBBBB....BBBBBB....",
    "....BBBBBB....BBBBBB....",
    "....BBBBBB....BBBBBB....",
    "........................",
]
# player walk frame-1 leg patches (from run-1 batch G, verbatim)
PLAYER_F1_PATCH = {
    20: '....LLLLLL....LLLLLL....', 21: '....LLLLLL....LLLLLL....',
    22: '....LLLLLL....LLLLLL....', 23: '....LLLLLL....LLLLLL....',
    24: '....LLLLLL....LLLLLL....', 25: '....LLLLLL....LLLLLL....',
    26: '....LLLLLL....BBBBBB....', 27: '....LLLLLL..............',
    28: '...BBBBBB...............', 29: '...BBBBBB...............',
    30: '........................',
}
# side profile (facing LEFT), STD body, same char semantics
SIDE = [
    "................",
    ".....hhhhhh.....",
    "....hhhhhhhh....",
    "....hhhhhhss....",
    "...ssKssssss....",
    "...ssssssss.....",
    "....ssssss......",
    "....TTTTTTTT....",
    "....TTTTTTTT....",
    "...tTTTTTTTT....",
    "...tTTTTTTTT....",
    "...tTTTAAATT....",
    "...tTTTTTTTT....",
    "...sTTTTTTTT....",
    "....KKKKKKK.....",
    ".....LLLLL......",
    ".....LLLLL......",
    ".....LLLLL......",
    ".....LLLLL......",
    ".....LLLLL......",
    ".....LLLLL......",
    ".....LLLLL......",
    "....BBBBBB......",
    "....BBBBBB......",
]
SIDE_F1 = patched(SIDE, {
    15: "....LLL.........", 16: "....LLL.........",
    17: "...LLL..........", 18: "...LLL..........",
    19: "...LLL..........", 20: "..LLL...........",
    21: "..LLL...........",
    22: ".BBBB....BBBBB..", 23: ".BBBB...........",
})
# side profile, PLAYER body (24x32, facing LEFT)
SIDE_PLAYER = [
    "........................",
    ".......hhhhhhhh.........",
    "......hhhhhhhhhh........",
    "......hhhhhhhhhh........",
    ".....ssssssssss.........",
    ".....sKssssssss.........",
    ".....ssssssssss.........",
    ".....ssssssssss.........",
    "......ssssss............",
    "......TTTTTTTTTTTT......",
    ".....TTTTTTTTTTTTTT.....",
    ".....tTTTTTTTTTTTTT.....",
    ".....tTTTTTTTTTTTTT.....",
    ".....tTTTTTAAATTTTT.....",
    ".....tTTTTTTTTTTTTT.....",
    ".....tTTTTTTTTTTTTT.....",
    ".....sTTTTTTTTTTTTT.....",
    ".....sTTTTTTTTTTTTT.....",
    "......KKKKKKKKKKKK......",
    "......LLLLLLLLLL........",
    "......LLLLLLLLLL........",
    "......LLLLLLLLLL........",
    "......LLLLLLLLLL........",
    "......LLLLLLLLLL........",
    "......LLLLLLLLLL........",
    "......LLLLLLLLLL........",
    "......LLLLLLLLLL........",
    "......LLLLLLLLLL........",
    ".....BBBBBBBBBBB........",
    ".....BBBBBBBBBBB........",
    ".....BBBBBBBBBBB........",
    "........................",
]
SIDE_PLAYER_F1 = patched(SIDE_PLAYER, {
    19: ".....LLLLLL.............", 20: ".....LLLLLL.............",
    21: "....LLLLLL..............", 22: "....LLLLLL..............",
    23: "....LLLLLL..............", 24: "...LLLLLL...............",
    25: "...LLLLLL...............", 26: "...LLLLLL...............",
    27: "...LLLLLL...............",
    28: "..BBBBBBB....BBBBBBB....", 29: "..BBBBBBB...............",
    30: "..BBBBBBB...............",
})
# seated legs (from run-1 nodding_seated pattern), rows 15..23 of STD canvas
SEATED_PATCH = {
    15: "..LLLLL..LLLLL..", 16: "..LLLLL..LLLLL..",
    17: "...LLL....LLL...", 18: "...LLL....LLL...",
    19: "...LLL....LLL...", 20: "...BBB....BBB...",
    21: "...BBB....BBB...", 22: "................",
    23: "..KKKKKKKKKKKK..",
}
# riding legs (straddle), rows 15..23 of STD canvas
RIDING_PATCH = {
    15: "..LLL......LLL..", 16: ".LLL........LLL.",
    17: ".LLL........LLL.", 18: ".LL..........LL.",
    19: ".LL..........LL.", 20: "BBB..........BBB",
    21: "BBB..........BBB", 22: "................",
    23: "................",
}

def stride(rows, leg_top, leg_bot):
    """Generic walk frame-1: spread L/B cells in leg rows away from centre."""
    out = []
    mid = len(rows[0]) / 2.0
    for i, row in enumerate(rows):
        if leg_top <= i <= leg_bot:
            cells = list(row)
            new = ['.'] * len(cells)
            for ci, ch in enumerate(cells):
                if ch in ('L', 'B'):
                    nci = ci - 1 if ci < mid else ci + 1
                    if 0 <= nci < len(cells):
                        new[nci] = ch
                        continue
                if new[ci] == '.':
                    new[ci] = ch if ch not in ('L', 'B') else new[ci]
            # preserve non-leg chars, then leg chars at shifted positions
            for ci, ch in enumerate(cells):
                if ch not in ('L', 'B'):
                    new[ci] = ch
            out.append(''.join(new))
        else:
            out.append(row)
    return out

def back_view(rows, head_rows):
    """Back of head: skin/eye/snout detail in head zone becomes hair.
    Chest emblem A becomes torso T (no emblem on a back)."""
    out = []
    for i, row in enumerate(rows):
        cells = list(row)
        if i < head_rows:
            cells = [('h' if ch in ('s', 'K', 'N', 'W') else ch) for ch in cells]
        else:
            cells = [('T' if ch == 'A' else ch) for ch in cells]
        out.append(''.join(cells))
    return out

def std_pal(p):
    """p: dict char->HEX key name. Returns char->hex with K/W base."""
    pal = {'K': HEX['ink'], 'W': HEX['paper']}
    for ch, name in p.items():
        pal[ch] = HEX[name]
    return pal
