#!/usr/bin/env python3
"""Render views_v4.png: v3 and v4 side by side at the same scale."""
import os, subprocess, tempfile
from PIL import Image, ImageDraw, ImageFont
os.chdir(os.path.dirname(os.path.abspath(__file__)))
tmp = tempfile.mkdtemp()
env = {k: v for k, v in os.environ.items() if k not in ("DISPLAY", "WAYLAND_DISPLAY")}
W, H = 900, 650
def render(stl, cam, n):
    src, out = f"{tmp}/{n}.scad", f"{tmp}/{n}.png"
    # centre the print-pose STL on the origin so both versions share one camera and scale
    import struct
    d = open(stl, "rb").read()
    if d[:5] == b"solid":
        v = [list(map(float, l.split()[1:])) for l in d.decode().splitlines() if l.strip().startswith("vertex")]
    else:
        v = [list(struct.unpack_from("<3f", d, 96 + 50*i + 12*j)) for i in range(struct.unpack_from("<I", d, 80)[0]) for j in range(3)]
    c = [(min(p[i] for p in v) + max(p[i] for p in v))/2 for i in range(3)]
    open(src, "w").write(f'color([0.95,0.45,0.1]) translate([{-c[0]},{-c[1]},{-c[2]}]) import("{os.path.abspath(stl)}");')
    subprocess.run(["xvfb-run", "-a", "openscad", "--colorscheme=Tomorrow", "--projection=o", f"--imgsize={W},{H}",
                    f"--camera={cam}", "-o", out, src], env=env, check=True, capture_output=True)
    return Image.open(out).convert("RGB")
f = lambda s: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", s)
rows = [("as printed", "0,0,0,55,0,35,260"), ("side profile (along the bar)", "0,0,0,0,0,0,260"), ("along the bar: how wide", "0,0,0,90,0,0,260")]
names = [("v3: 20 mm wide, jaws 16 in, 23.9 g, 1 h 6", "oven_holder_v3.stl"), ("v4: 10 mm wide, jaws 5.5 in", "oven_holder_v4.stl")]
sheet = Image.new("RGB", (2*W, 3*H), "white")
for i, (title, stl) in enumerate(names):
    for j, (label, cam) in enumerate(rows):
        im = render(stl, cam, f"{i}{j}")
        d = ImageDraw.Draw(im)
        d.rectangle([0, 0, W-1, 40], fill=(248, 248, 248)); d.text((12, 8), f"{title}  |  {label}", font=f(21), fill=(0, 0, 0))
        d.rectangle([0, 0, W-1, H-1], outline=(170, 170, 170))
        sheet.paste(im, (i*W, j*H))
sheet.save("views_v4.png")
