#!/usr/bin/env python3
"""Build viewer_v2.html (self-contained, offline, plain WebGL) from oven_holder_v2.scad."""
import base64, json, os, re, struct, subprocess, tempfile

here = os.path.dirname(os.path.abspath(__file__))
os.chdir(here)
src = open("oven_holder_v2.scad").read()
P = {k: float(v) for k, v in re.findall(r"^(\w+)\s*=\s*(-?[\d.]+);", src, re.M)}
tmp = tempfile.mkdtemp()

def triangles(part):
    out = f"{tmp}/{part}.stl"
    subprocess.run(["openscad", "-o", out, "-D", f'part="v_{part}"', "oven_holder_v2.scad"], check=True, capture_output=True)
    data = open(out, "rb").read()
    if data[:5] == b"solid":  # ASCII STL
        v = [float(x) for line in data.decode().splitlines() if line.strip().startswith("vertex") for x in line.split()[1:]]
    else:
        n = struct.unpack_from("<I", data, 80)[0]
        v = [x for i in range(n) for x in struct.unpack_from("<9f", data, 84 + 50 * i + 12)]
    return base64.b64encode(struct.pack(f"<{len(v)}f", *v)).decode()

meshes = {p: triangles(p) for p in ["clamp", "plain", "bar", "standoffs", "tablet", "screen", "glass"]}
xs = P["standoff_cc"] / 2
cfg = dict(xc=xs - P["side_gap"] - P["clip_w"] / 2, xs=xs, clipW=P["clip_w"], reach=P["jaw_reach"] + P["side_gap"],
           plainX=P["plain_x"], tabCx=P["tab_cx"])
html = open("viewer_template.html").read()
html = html.replace("/*MESHES*/null", json.dumps(meshes)).replace("/*CFG*/null", json.dumps(cfg))
open("viewer_v2.html", "w").write(html)
print("viewer_v2.html", os.path.getsize("viewer_v2.html"), "bytes")
