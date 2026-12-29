# SkidZ generated sprite pack

Pixel-art game assets and their original construction/verification records. This repository is an art pack, not the runnable game.

- `png/`: final transparent-background sprites.
- `sheets/`: original and locally rendered sprite sheets.
- `part2-work/`: historical generation scripts and intermediate records.
- [MANIFEST.md](MANIFEST.md): generation provenance and coverage notes.
- `verification.json`: historical per-asset verification records.

## Verify the current checkout

With Python 3 and Pillow installed (verified locally with Pillow 13.0.0):

```sh
python verify_assets.py
```

The verifier reads the recorded palette, compares filenames and dimensions, decodes every PNG and checks all visible pixels and alpha. It does not execute the historical generator scripts or require a Figma connection.

At revision `d5280a5dfc62a4adcc0970ad999bed46def9847f`, `png/` contains 1,449 images; 1,448 appear in the historical verification records. The additional `cop_street_down_0.png` is 64 × 96 and is explicitly checked. One historical size flag (`pigpen_pigpen_mud.png`) is false even though the recorded and freshly decoded dimensions both equal 64 × 64. The original evidence is preserved; the fresh check verifies the actual image instead of treating that flag as current truth. All 1,449 images pass the current pixel and dimension check. This does not establish completion of every art-spec task, correspondence to the original Figma exports, or in-game integration.
