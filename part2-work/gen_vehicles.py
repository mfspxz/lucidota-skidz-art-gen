#!/usr/bin/env python3
"""Stage 4 — vehicles: 4-dir rotations, damage states, bus routes, light-bar off,
SkyTrain second car. Rides: 4-dir rotations + mounted composites.
All transforms operate on the run-1 sprites' own pixels (PIL), canon colours only."""
import hashlib, json, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from core import *
from PIL import Image

REG = []
HERE = os.path.dirname(os.path.abspath(__file__))

def load_img(name):
    return Image.open(os.path.join(PNG, name.replace('/', '_') + '.png')).convert('RGBA')

def save_img(name, im):
    path = os.path.join(PNG, name.replace('/', '_') + '.png')
    im.save(path)
    REG.append({'name': name, 'file': path, 'w': im.size[0], 'h': im.size[1], 'part': 2})

VEHICLES = ['rustbucket','sedan','taxi','cop_car_vpd','piggy_patrol','cps_van','ambulance',
            'fire_truck','garbage_truck','engineering_truck','street_sweeper','bus_day',
            'bus_night','skytrain_car','delivery_van','pickup_truck','tow_truck',
            'moving_truck','food_truck','cybertruck']

def damage(im, name, smashed):
    rng = random.Random(hashlib.sha256(name.encode()).hexdigest())
    im = im.copy()
    px = im.load()
    w, h = im.size
    solid = [(x, y) for y in range(h) for x in range(w) if px[x, y][3] > 0]
    if not solid: return im
    ink = (7, 6, 11, 255); dim = (207, 197, 165, 255); grey = (119, 113, 123, 255)
    n = 26 if smashed else 10
    for _ in range(n):
        x, y = rng.choice(solid)
        ln = rng.randint(2, 7 if smashed else 4)
        col = rng.choice([ink, dim, grey] if smashed else [ink, dim])
        for i in range(ln):
            if (x + i, y) in solid and px[x + i, y][3] > 0:
                px[x + i, y] = col
    if smashed:
        # cracked glass: window-toned cells (neon / paperdim) get grey crack crosses
        for (x, y) in solid:
            r, g, b, a = px[x, y]
            if (r, g, b) in ((40, 214, 220), (207, 197, 165)) and rng.random() < 0.22:
                px[x, y] = grey
    return im

for v in VEHICLES:
    im = load_img('vehicle/' + v)
    save_img(f'vehicle/{v}_north', im.transpose(Image.ROTATE_90))
    save_img(f'vehicle/{v}_south', im.transpose(Image.ROTATE_270))
    save_img(f'vehicle/{v}_west', im.transpose(Image.FLIP_LEFT_RIGHT))
    save_img(f'vehicle/{v}_dented', damage(im, v + '_dented', False))
    save_img(f'vehicle/{v}_smashed', damage(im, v + '_smashed', True))

# bus route recolours: pink route blob -> route colours
bus = load_img('vehicle/bus_day')
for route, col in (('16', (70, 255, 125, 255)), ('20', (255, 148, 31, 255)), ('r5', (233, 39, 169, 255))):
    im = bus.copy(); px = im.load()
    for y in range(im.size[1]):
        for x in range(im.size[0]):
            r, g, b, a = px[x, y]
            if (r, g, b) == (255, 46, 154) and a > 0:
                px[x, y] = col
    save_img(f'vehicle/bus_{route}', im)

# cop car light-bar off: danger/neon/yellow cluster on the roof -> paper roof tone
cop = load_img('vehicle/cop_car_vpd')
px = cop.load()
bar = [(x, y) for y in range(cop.size[1]) for x in range(cop.size[0])
       if px[x, y][:3] in ((239, 30, 80), (40, 214, 220), (245, 232, 74)) and px[x, y][3] > 0]
if bar:
    xs = [p[0] for p in bar]; ys = [p[1] for p in bar]
    for (x, y) in bar:
        px[x, y] = (243, 236, 217, 255)
save_img('vehicle/cop_car_vpd_lights_off', cop)

# SkyTrain second car: mirrored, magenta stripe variant
sky = load_img('vehicle/skytrain_car')
im = sky.transpose(Image.FLIP_LEFT_RIGHT); px = im.load()
for y in range(im.size[1]):
    for x in range(im.size[0]):
        r, g, b, a = px[x, y]
        if (r, g, b) == (40, 214, 220) and a > 0:
            px[x, y] = (233, 39, 169, 255)
save_img('vehicle/skytrain_car_b', im)

# --- rides: rotations + mounted composites ---
RIDES = ['bmx','bicycle_city','vendor_bike','trike','wheelchair','mobility_scooter',
         'skateboard','shopping_cart','stroller','dolly']
for r in RIDES:
    im = load_img('ride/' + r)
    save_img(f'ride/{r}_north', im.transpose(Image.ROTATE_90))
    save_img(f'ride/{r}_south', im.transpose(Image.ROTATE_270))
    save_img(f'ride/{r}_west', im.transpose(Image.FLIP_LEFT_RIGHT))

# mounted: STD rider (street palette) composited over the ride on a 64x96 canvas
RIDER_PAL = std_pal({'h':'panel','s':'paper','T':'olive','t':'panel','A':'paperdim','L':'block','B':'ink'})
rider_top = STD[:15]  # head+torso+belt
seated = patched(STD, SEATED_PATCH)[15:]
rider_grid = rider_top + seated
rider_im = Image.new('RGBA', (64, 96), (0, 0, 0, 0))
_tmp = os.path.join(HERE, '_rider.png')
render(rider_grid, RIDER_PAL, 4, _tmp)
rider_im = Image.open(_tmp).convert('RGBA')
for r in ('bmx','bicycle_city','vendor_bike','trike','wheelchair','mobility_scooter','skateboard'):
    ride = load_img('ride/' + r)
    canvas = Image.new('RGBA', (64, 96), (0, 0, 0, 0))
    canvas.alpha_composite(ride, (0, 96 - ride.size[1]))
    canvas.alpha_composite(rider_im, (0, 0))
    save_img(f'ride/{r}_mounted', canvas)

json.dump(REG, open(os.path.join(HERE, 'stage4.json'), 'w'), indent=1)
print('stage4 sprites:', len(REG))
