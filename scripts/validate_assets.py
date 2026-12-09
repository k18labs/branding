#!/usr/bin/env python3
"""Validate SVG structure and the asset directory. Python stdlib only."""
from pathlib import Path
import json
import re
import sys
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
PRODUCTS = ("k18", "k18-arm", "relay", "seal", "vNET", "memguard", "atomik", "nucleus")
SVG_NS = "{http://www.w3.org/2000/svg}"
errors = []
for item in sorted(ROOT.rglob("*.svg")):
    rel = item.relative_to(ROOT)
    text = item.read_text(encoding="utf-8")
    try:
        root = ET.fromstring(text)
    except ET.ParseError as exc:
        errors.append(f"{rel}: invalid XML: {exc}")
        continue
    if root.tag != SVG_NS + "svg":
        errors.append(f"{rel}: expected SVG root")
    vb = root.get("viewBox")
    if vb:
        vals = vb.split()
        if len(vals) != 4 or any(not re.fullmatch(r"-?\d+(?:\.\d+)?", x) for x in vals) or float(vals[2]) <= 0 or float(vals[3]) <= 0:
            errors.append(f"{rel}: invalid viewBox")
    else:
        errors.append(f"{rel}: missing viewBox")
    if root.findall(".//" + SVG_NS + "image"):
        errors.append(f"{rel}: embedded raster images not allowed")
    if re.search(r"<script\b|onload\s*=|javascript:", text, re.I):
        errors.append(f"{rel}: executable content not allowed")
for product in PRODUCTS:
    for filename in ("icon.svg", "banner.svg", "wordmark.svg"):
        if not (ROOT / "products" / product / filename).exists():
            errors.append(f"products/{product}/{filename}: missing")
atomik = ET.parse(ROOT / "products/atomik/icon.svg").getroot()
core = atomik.find(SVG_NS + "circle")
if core is None or core.get("r") != "11":
    errors.append("atomik: corrected green center must be a circle of radius 11")
if atomik.get("viewBox") != "0 0 210 210":
    errors.append("atomik: expected square 210x210 coordinate system")
colors = json.loads((ROOT / "tokens/colors.json").read_text())
if len(colors.get("products", {})) != len(PRODUCTS):
    errors.append("tokens: wrong number of product colors")
if errors:
    print("\n".join("ERROR " + x for x in errors), file=sys.stderr)
    sys.exit(1)
print(f"Validated {len(list(ROOT.rglob('*.svg')))} SVGs, product assets, and brand tokens.")
