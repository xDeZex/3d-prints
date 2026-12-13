"""Verify R1: per-segment retract/unretract counts and values, net E vs original, start/end code untouched."""
import re, sys
from collections import defaultdict
orig, new = (open(p).read().split("\n") for p in sys.argv[1:3])
assert len(orig) == len(new), "line count differs"
def esum(ls):
    return sum(float(m.group(1)) for l in ls for m in [re.match(r"^G[01] [^;]*E(-?\.?[\d.]+)", l)] if m)
eo, en = esum(orig), esum(new)
print("net E original %.5f  new %.5f  diff %.5f mm (%.5f %%)" % (eo, en, en - eo, 100 * (en - eo) / eo))
first = next(i for i, l in enumerate(orig) if l.startswith(";LAYER_CHANGE"))
last = max(i for i, l in enumerate(orig) if l.startswith(";TYPE:Custom"))
diffs = [i for i, (a, b) in enumerate(zip(orig, new)) if a != b]
print("changed lines %d, range %d..%d; start code ends line %d, end code starts line %d; outside body changed: %d"
      % (len(diffs), diffs[0] + 1, diffs[-1] + 1, first + 1, last + 1, sum(1 for i in diffs if i < first or i >= last)))
z, st = None, defaultdict(lambda: {"ret": defaultdict(int), "unret": defaultdict(int), "z": [1e9, -1e9]})
for i, l in enumerate(new):
    if l.startswith(";Z:"):
        z = float(l[3:])
    m = re.match(r"^G1 E(-?\.?[\d.]+) F\d+", l)
    if m and first <= i < last:
        k = int(l.split("seg")[1]) if "; R1 seg" in l else 0
        v = float(m.group(1))
        st[k]["ret" if v < 0 else "unret"][abs(v)] += 1
        st[k]["z"] = [min(st[k]["z"][0], z), max(st[k]["z"][1], z)]
print("seg  layerZ        retracts            unretracts")
for k in sorted(st):
    s = st[k]
    print("%-4s %5.1f-%-5.1f %-20s %-20s" % (k or "orig", s["z"][0], s["z"][1],
          " ".join("%dx%.2f" % (n, v) for v, n in sorted(s["ret"].items())),
          " ".join("%dx%.2f" % (n, v) for v, n in sorted(s["unret"].items()))))
