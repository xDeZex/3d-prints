#!/usr/bin/env python3
"""Watertight/bed-fit checks, slice summary and stand stability for each concept."""
import re, math, glob, os
import numpy as np, trimesh

os.chdir(os.path.dirname(os.path.abspath(__file__)))
BED = (260, 260); MARGIN = 5
TAB_MASSES = (425, 450, 480)

def gcode_stats(p):
    t = g = None
    for line in open(p, errors="ignore"):
        if "estimated printing time (normal mode)" in line: t = line.split("=")[1].strip()
        if line.startswith("; filament used [g]") or line.startswith("; total filament used [g]"): g = float(line.split("=")[1])
    return t, g

print("== parts ==")
grams = {}
for stl in ["a_case", "a_arm", "b_case", "b_blade"]:
    m = trimesh.load(f"stl/{stl}.stl")
    ext = m.bounds[1] - m.bounds[0]
    fits = ext[0] + 2*MARGIN <= BED[0] and ext[1] + 2*MARGIN <= BED[1]
    t, g = gcode_stats(f"gcode/{stl}.gcode") if os.path.exists(f"gcode/{stl}.gcode") else (None, None)
    grams[stl] = g
    qty = "x2 (both in one gcode)" if not stl.endswith("case") else "x1 (with supports)"
    print(f"{stl:8s} watertight={m.is_watertight} size={ext.round(1).tolist()} fits_bed={fits} {qty} time={t} grams={g}")

print("\n== stand stability (world: -Y = toward viewer, Z up) ==")
for c, hook in [("a", "a_arm"), ("b", "b_blade")]:
    parts = trimesh.load(f"stl/{c}_stand_parts.stl"); tab = trimesh.load(f"stl/{c}_stand_tablet.stl")
    zmin = parts.bounds[0][2]
    v = parts.vertices; contact = v[v[:, 2] < zmin + 0.3]
    y_front, y_back = contact[:, 1].min(), contact[:, 1].max()
    m_parts = (grams[f"{c}_case"] or 0) + (grams[hook] or 0)
    for mt in TAB_MASSES:
        com = (parts.center_mass*m_parts + tab.center_mass*mt) / (m_parts + mt)
        mf, mb = com[1] - y_front, y_back - com[1]
        ztop = max(parts.bounds[1][2], tab.bounds[1][2])
        f_tip = (m_parts + mt)/1000*9.81*mb/ztop
        if mt == 450:
            print(f"{c.upper()}: min z={zmin:.2f} tablet min z={tab.bounds[0][2]:.2f} footprint depth={y_back-y_front:.1f} mm, "
                  f"printed parts {m_parts:.0f} g, CoM height {com[2]:.1f} mm")
        print(f"   tablet {mt} g: CoM {mf:.1f} mm behind front contact, {mb:.1f} mm ahead of rear foot; "
              f"tip angles fwd {math.degrees(math.atan(mf/com[2])):.1f} deg / back {math.degrees(math.atan(mb/com[2])):.1f} deg; "
              f"push at top edge ({ztop:.0f} mm) to tip back: {f_tip:.2f} N")
    # screen angle from the tablet slab normal
    print(f"   screen angle: tablet top z={tab.bounds[1][2]:.1f}")
