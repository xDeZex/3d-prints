import re
import struct
import sys

BED = 260.0
MARGIN = 5.0
TOL = 8.0


def read_stl(path):
    data = open(path, "rb").read()
    n = struct.unpack_from("<I", data, 80)[0] if len(data) >= 84 else -1
    if len(data) == 84 + 50 * n:
        tris = []
        for i in range(n):
            v = struct.unpack_from("<12f", data, 84 + 50 * i)
            tris.append([v[3:6], v[6:9], v[9:12]])
        return tris
    nums = re.findall(rb"vertex\s+(\S+)\s+(\S+)\s+(\S+)", data)
    pts = [tuple(float(c) for c in m) for m in nums]
    if not pts or len(pts) % 3:
        sys.exit("place: cannot parse STL " + path)
    return [pts[i:i + 3] for i in range(0, len(pts), 3)]


def write_stl(path, tris):
    with open(path, "wb") as f:
        f.write(b"placed".ljust(80, b"\0") + struct.pack("<I", len(tris)))
        for t in tris:
            f.write(struct.pack("<12fH", 0, 0, 0, *t[0], *t[1], *t[2], 0))


def place(src, dst, cx, cy, align):
    tris = read_stl(src)
    pts = [p for t in tris for p in t]
    span = lambda i: max(p[i] for p in pts) - min(p[i] for p in pts)
    if (align == "x" and span(1) > span(0)) or (align == "y" and span(0) > span(1)):
        tris = [[(-p[1], p[0], p[2]) for p in t] for t in tris]
        pts = [p for t in tris for p in t]
    lo = [min(p[i] for p in pts) for i in range(3)]
    hi = [max(p[i] for p in pts) for i in range(3)]
    dx, dy, dz = cx - (lo[0] + hi[0]) / 2, cy - (lo[1] + hi[1]) / 2, -lo[2]
    box = (cx - (hi[0] - lo[0]) / 2, cy - (hi[1] - lo[1]) / 2, cx + (hi[0] - lo[0]) / 2, cy + (hi[1] - lo[1]) / 2)
    if box[0] < MARGIN or box[1] < MARGIN or box[2] > BED - MARGIN or box[3] > BED - MARGIN:
        sys.exit("place: footprint X %.1f..%.1f Y %.1f..%.1f leaves the bed less %g mm margin" % (box[0], box[2], box[1], box[3], MARGIN))
    write_stl(dst, [[(p[0] + dx, p[1] + dy, p[2] + dz) for p in t] for t in tris])
    print("part footprint X %.1f..%.1f Y %.1f..%.1f" % (box[0], box[2], box[1], box[3]))
    open(dst + ".box", "w").write("%.3f %.3f %.3f %.3f" % box)


def extents(gcode, box):
    xs, ys, layer, x, y = [], [], 0, 0.0, 0.0
    for line in open(gcode, errors="replace"):
        if line.startswith(";LAYER_CHANGE"):
            layer += 1
            if layer > 1:
                break
        if layer != 1 or not line.startswith("G1 "):
            continue
        mx, my, me = (re.search(r" %s(-?[\d.]+)" % a, line) for a in "XYE")
        if mx:
            x = float(mx.group(1))
        if my:
            y = float(my.group(1))
        if (mx or my) and me and float(me.group(1)) > 0 and x < 270:
            xs.append(x)
            ys.append(y)
    if not xs:
        sys.exit("place: no first-layer extrusion found in " + gcode)
    got = (min(xs), min(ys), max(xs), max(ys))
    print("first layer extents (incl. brim) X %.1f..%.1f Y %.1f..%.1f" % (got[0], got[2], got[1], got[3]))
    if any(abs(g - b) > TOL for g, b in zip(got, box)):
        sys.exit("place: first layer is off the intended footprint by more than %g mm" % TOL)


if __name__ == "__main__":
    a = sys.argv
    if a[1] == "place":
        place(a[2], a[3], float(a[4]), float(a[5]), a[6] if len(a) > 6 else "")
    else:
        extents(a[2], [float(v) for v in a[3:7]])
