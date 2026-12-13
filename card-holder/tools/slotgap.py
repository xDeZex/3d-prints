"""slotgap.py GCODE LAYER: Y levels of X-parallel outer-wall segments in one layer (bed Y = c - model Z)."""
import re, sys
from collections import defaultdict
path, want = sys.argv[1], int(sys.argv[2])
layer = 0; typ = None; x = y = 0.0; lv = defaultdict(float)
for line in open(path):
    if line.startswith(";LAYER_CHANGE"): layer += 1; continue
    if line.startswith(";TYPE:"): typ = line[6:].strip(); continue
    if layer != want or not line.startswith("G1 "): continue
    mx = re.search(r"X(-?[\d.]+)", line); my = re.search(r"Y(-?[\d.]+)", line); me = re.search(r"E(-?[\d.]+)", line)
    nx = float(mx.group(1)) if mx else x; ny = float(my.group(1)) if my else y
    if me and float(me.group(1)) > 0 and typ in ("Outer wall",) and abs(ny - y) < 0.005 and abs(nx - x) > 0.3:
        lv[round(y, 3)] += abs(nx - x)
    x, y = nx, ny
ymax = max(lv)
for k in sorted(lv, reverse=True):
    print(f"Y {k:8.3f}  depth from rear-face line {ymax - k:6.3f}  length {lv[k]:7.1f}")
