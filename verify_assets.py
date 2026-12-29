#!/usr/bin/env python3
"""Check the committed sprite pack without running its art generators."""
import ast
import json
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent
# The existing pack has one additional standalone sprite not in verification.json.
# Its presence and dimensions are verified explicitly, not silently ignored.
EXTRA = {"cop_street_down_0.png": (64, 96)}


def verify(root):
    tree = ast.parse((root / "part2-work/core.py").read_text(encoding="utf-8"))
    palette = ast.literal_eval(next(n.value for n in tree.body if isinstance(n, ast.Assign)
                                     and any(isinstance(t, ast.Name) and t.id == "HEX" for t in n.targets)))
    canon = {tuple(bytes.fromhex(color)) for color in palette.values()}
    if len(canon) != 21:
        raise ValueError("expected the recorded 21-color palette")
    rows = json.loads((root / "verification.json").read_text(encoding="utf-8"))
    expected = {}
    historical_flags = []
    for row in rows:
        name = Path(row["file"]).name
        if name in expected:
            raise ValueError(f"duplicate recorded sprite: {name}")
        expected[name] = (row["w"], row["h"])
        if not row["size_ok"]:
            historical_flags.append(name)
    if expected.keys() & EXTRA.keys():
        raise ValueError("extra-sprite exception overlaps the manifest; reconcile the inventory")
    expected.update(EXTRA)
    actual = {p.name for p in (root / "png").glob("*.png")}
    if actual != expected.keys():
        raise ValueError(f"missing: {sorted(expected.keys() - actual)}; unrecorded: {sorted(actual - expected.keys())}")
    for name, size in sorted(expected.items()):
        with Image.open(root / "png" / name) as image:
            if image.format != "PNG" or image.size != size:
                raise ValueError(f"{name}: format or dimensions mismatch; expected PNG {size}")
            image.verify()
        with Image.open(root / "png" / name) as image:
            image.load()
            colors = image.convert("RGBA").getcolors(image.width * image.height)
            if any((alpha not in (0, 255)) or (alpha == 255 and (r, g, b) not in canon)
                   for _, (r, g, b, alpha) in colors):
                raise ValueError(f"{name}: visible pixel outside canon or partial transparency")
    return {"inventory_rows": len(rows), "pngs_verified": len(expected),
            "extra_sprites": sorted(EXTRA), "historical_size_flags": historical_flags,
            "palette_colors": len(canon)}


if __name__ == "__main__":
    print(json.dumps(verify(ROOT), indent=2))
