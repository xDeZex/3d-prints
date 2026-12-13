"""Orientation analysis of an STL: layer-by-layer support need at a given layer height.

Usage: python3 -I orient.py MODEL.stl [LAYER]
For each orientation: height, bed contact, number of first-layer islands, overhang face area
(down-facing faces steeper than 45 deg from vertical, excluding the bed), and per-layer
unsupported area = layer minus (previous layer grown by layer*tan(45 deg)).  Each unsupported
region is classed by its narrowest width (2 x inscribed radius): <= 3 mm is a short bridge /
edge overhang the printer can manage; larger needs support or sags.
"""
import sys
from math import radians, tan

import numpy as np
import shapely
import trimesh
from shapely.ops import unary_union

model = trimesh.load(sys.argv[1], force="mesh")
LAYER = float(sys.argv[2]) if len(sys.argv) > 2 else 0.2
GROW = LAYER * tan(radians(45))
BAD_WIDTH = 3.0


def rot(axis, deg):
    return trimesh.transformations.rotation_matrix(radians(deg), axis)


X, Y, Z = (1, 0, 0), (0, 1, 0), (0, 0, 1)
ORIENTS = {
    "flat, back down (as supplied)": np.eye(4),
    "flat, front down": rot(X, 180),
    "upright, open side down (+X up)": rot(Y, -90),
    "upright, end-stop side down (-X up)": rot(Y, 90),
    "upright, bottom edge down (+Y up, lug on top)": rot(X, 90),
    "open side down, leaned 20 deg about long axis": rot(X, 20) @ rot(Y, -90),
    "open side down, leaned 45 deg about long axis": rot(X, 45) @ rot(Y, -90),
    "flat, tilted 45 deg (open side down)": rot(Y, -45),
}


def polys(mesh, z):
    sec = mesh.section(plane_origin=(0, 0, z), plane_normal=(0, 0, 1))
    if sec is None:
        return shapely.Polygon()
    planar, _ = sec.to_planar(to_2D=np.eye(4))
    shapes = [shapely.Polygon(p.exterior.coords, [i.coords for i in p.interiors]) for p in planar.polygons_full]
    geom = unary_union(shapes) if shapes else shapely.Polygon()
    return geom


def inscribed_width(region):
    lo, hi = 0.0, 20.0
    for _ in range(18):
        mid = (lo + hi) / 2
        if region.buffer(-mid).is_empty:
            hi = mid
        else:
            lo = mid
    return 2 * lo


def analyse(name, matrix):
    m = model.copy()
    m.apply_transform(matrix)
    m.apply_translation((0, 0, -m.bounds[0][2]))
    height = m.bounds[1][2]
    ext = m.bounds[1][:2] - m.bounds[0][:2]
    n = m.face_normals
    centz = m.triangles_center[:, 2]
    down = (n[:, 2] < -np.cos(radians(45))) & (centz > 0.05)
    overhang = m.area_faces[down].sum()
    first = polys(m, LAYER / 2)
    islands = len(getattr(first, "geoms", [first])) if not first.is_empty else 0
    prev = first
    unsupported, worst, regions = 0.0, (0.0, None), 0
    z = LAYER * 1.5
    while z < height:
        cur = polys(m, z)
        free = cur.difference(prev.buffer(GROW + 0.02))
        for g in getattr(free, "geoms", [free]):
            if g.is_empty or g.area < 0.05:
                continue
            w = inscribed_width(g)
            if w <= 0.25:
                continue
            unsupported += g.area * (1 if w > BAD_WIDTH else 0)
            regions += 1
            if w > worst[0]:
                worst = (w, round(z, 2))
        prev = cur
        z += LAYER
    print(f"{name}\n  height {height:.2f} mm, footprint box {ext[0]:.1f} x {ext[1]:.1f}, bed contact {first.area:.0f} mm2 in {islands} islands,"
          f" aspect h/min-base {height / max(min(ext), 0.01):.1f}\n  down-facing faces >45 deg {overhang:.0f} mm2;"
          f" unsupported regions {regions}, area in regions wider than {BAD_WIDTH} mm {unsupported:.0f} mm2, widest unsupported span {worst[0]:.2f} mm at z {worst[1]}")


for name, matrix in ORIENTS.items():
    analyse(name, matrix)
