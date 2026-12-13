"""Rewrite retraction length per 10 mm Z segment in a relative-E (M83) OrcaSlicer G-code.
Usage: python3 -I retract_segments.py IN.gcode OUT.gcode
Each retract `G1 E-<r> F..` in the print body gets the length of its layer's segment and the next
unretract `G1 E<r> F..` gets the same amount (pairs, so net E is unchanged). An unpaired retract (the last
one, before the end code) and everything before the first ;LAYER_CHANGE or after the final ;TYPE:Custom
(start and end code) are left as they are."""
import re, sys

SEGS = [(10.0, 0.4), (20.0, 0.6), (30.0, 0.8), (40.0, 1.0), (50.0, 1.2), (60.0, 1.6)]
BASE = 0.8
RET = re.compile(r"^G1 E-(\.?[\d.]+) (F\d+)\s*$")
UNRET = re.compile(r"^G1 E(\.?[\d.]+) (F\d+)\s*$")

def seg(z):
    for i, (top, length) in enumerate(SEGS):
        if z <= top + 1e-6:
            return i + 1, length
    sys.exit("Z %.3f above last segment" % z)

def main(src, dst):
    lines = open(src).read().split("\n")
    first = next(i for i, l in enumerate(lines) if l.startswith(";LAYER_CHANGE"))
    last = max(i for i, l in enumerate(lines) if l.startswith(";TYPE:Custom"))
    assert not any(re.match(r"^M82(\s|;|$)", l) for l in lines), "absolute E found"
    z, pending, out = None, None, []
    edits = []  # (line, seg, kind, old, new)
    for i, l in enumerate(lines):
        if first <= i < last:
            if l.startswith(";Z:"):
                z = float(l[3:])
            m = RET.match(l)
            if m:
                assert pending is None, "retract without unretract before line %d" % (i + 1)
                assert abs(float(m.group(1)) - BASE) < 1e-9, l
                s, length = seg(z)
                pending = (i, s, length, m.group(2))
            elif UNRET.match(l) and pending:
                m = UNRET.match(l)
                assert abs(float(m.group(1)) - BASE) < 1e-9, l
                ri, s, length, rf = pending
                lines[ri] = "G1 E-%.2f %s ; R1 seg%d" % (length, rf, s)
                lines[i] = "G1 E%.2f %s ; R1 seg%d" % (length, m.group(2), s)
                edits.append((ri + 1, i + 1, s, length))
                pending = None
            elif pending and re.match(r"^G[01] .*E", l):
                sys.exit("extrusion between retract and unretract at line %d: %s" % (i + 1, l))
    open(dst, "w").write("\n".join(lines))
    print("pairs edited: %d; unpaired retract left at %.1f: %s" % (len(edits), BASE, "line %d" % (pending[0] + 1) if pending else "none"))

if __name__ == "__main__":
    main(*sys.argv[1:3])
