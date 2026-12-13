"""layer1.py GCODE PNG [LAYER_INDEX]: render one layer's extrusions by ;TYPE:, report brim/support stats and seam starts."""
import re, sys
from collections import Counter, defaultdict
from PIL import Image, ImageDraw
path, png = sys.argv[1], sys.argv[2]
want = int(sys.argv[3]) if len(sys.argv) > 3 else 1
layer = 0; typ = None; x = y = 0.0; segs = defaultdict(list); types = Counter(); seam = []
prev_extruding = False
for line in open(path):
    if line.startswith(";LAYER_CHANGE"):
        layer += 1; continue
    if line.startswith(";TYPE:"):
        typ = line[6:].strip(); types[typ] += 1; prev_extruding = False; continue
    if not line.startswith(("G1 ", "G0 ", "G2 ", "G3 ")):
        continue
    nx, ny = x, y
    mx = re.search(r"X(-?[\d.]+)", line); my = re.search(r"Y(-?[\d.]+)", line); me = re.search(r"E(-?[\d.]+)", line)
    if mx: nx = float(mx.group(1))
    if my: ny = float(my.group(1))
    ext = me is not None and float(me.group(1)) > 0 and (mx or my)
    if ext and typ == "Outer wall" and not prev_extruding and layer > 5:
        seam.append((round(x, 1), round(y, 1)))
    prev_extruding = bool(ext)
    if ext and layer == want:
        segs[typ].append(((x, y), (nx, ny)))
    x, y = nx, ny
pts = [p for s in segs.values() for seg in s for p in seg]
x0 = min(p[0] for p in pts) - 2; y0 = min(p[1] for p in pts) - 2; x1 = max(p[0] for p in pts) + 2; y1 = max(p[1] for p in pts) + 2
S = 12
img = Image.new("RGB", (int((x1 - x0) * S), int((y1 - y0) * S)), "white"); d = ImageDraw.Draw(img)
col = {"Outer wall": "red", "Inner wall": "orange", "Brim": "green", "Support": "blue", "Bottom surface": "gray", "Gap infill": "purple"}
for t, s in segs.items():
    for (a, b) in s:
        d.line([((a[0] - x0) * S, (y1 - a[1]) * S), ((b[0] - x0) * S, (y1 - b[1]) * S)], fill=col.get(t, "black"), width=3)
img.save(png)
print("layer", want, {t: len(s) for t, s in segs.items()}, "bbox", round(x0 + 2, 2), round(y0 + 2, 2), round(x1 - 2, 2), round(y1 - 2, 2))
print("support features in file:", {t: n for t, n in types.items() if "upport" in t})
ys = Counter(round(p[1]) for p in seam); print("outer-wall loop starts by Y (layer>5):", sorted(ys.items()))
