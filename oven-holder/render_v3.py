#!/usr/bin/env python3
"""Render views_v3.png: the clamp holder, how it prints, and its first layer on the plate (from the G-code)."""
import os, re, subprocess, tempfile
from PIL import Image, ImageDraw, ImageFont
os.chdir(os.path.dirname(os.path.abspath(__file__)))
tmp = tempfile.mkdtemp()
env = {k: v for k, v in os.environ.items() if k not in ("DISPLAY", "WAYLAND_DISPLAY")}
W, H = 1000, 750
def render(view, cam, name):
    out = f"{tmp}/{name}.png"
    subprocess.run(["xvfb-run", "-a", "openscad", "--colorscheme=Tomorrow", "--projection=o", "-D", f'view3="{view}"',
                    f"--imgsize={W},{H}", f"--camera={cam}", "-o", out, "oven_holder_v3.scad"], env=env, check=True, capture_output=True)
    return Image.open(out).convert("RGB")
f = lambda s: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", s)

plate = Image.new("RGB", (W, H), (248, 248, 248))
d = ImageDraw.Draw(plate)
k, ox, oy = 2.5, (W - 650) / 2, 70
P = lambda x, y: (ox + x * k, oy + (260 - y) * k)
d.rectangle([*P(0, 260), *P(260, 0)], outline=(60, 60, 60), width=3, fill=(232, 228, 215))
x = y = 0.0
layer = 0
for line in open("gcode/clamp_v3-petg.gcode"):
    if line.startswith(";LAYER_CHANGE") or line.startswith("; CHANGE_LAYER"):
        layer += 1
        if layer > 1: break
    if not line.startswith(("G0 ", "G1 ")): continue
    w = dict((m[0], float(m[1:])) for m in re.findall(r"[XYE]-?\d*\.?\d+", line.split(";")[0]))
    nx, ny = w.get("X", x), w.get("Y", y)
    if layer == 1 and w.get("E", 0) > 0 and ("X" in w or "Y" in w):
        d.line([P(x, y), P(nx, ny)], fill=(220, 90, 20), width=1)
    x, y = nx, ny
d.text((ox, oy + 660), "front of printer (south); bed 260 x 260, part centred at 130,130", font=f(18), fill=(0, 0, 0))

views = [("from behind: jaws, lead-in, relief between two short lands", render("part", "212,-14,0,65,0,50,170", "a")),
         ("on the bar and standoff (tablet ledge to the left)", render("scene", "212,0,-10,70,0,130,330", "b")),
         ("as printed: bar axis up, clip end on the plate", render("print", "10,0,18,60,0,35,260", "c")),
         ("first layer incl. brim, from the G-code", plate)]
sheet = Image.new("RGB", (2 * W, 2 * H), "white")
for i, (title, im) in enumerate(views):
    di = ImageDraw.Draw(im)
    di.rectangle([0, 0, W - 1, 40], fill=(248, 248, 248)); di.text((12, 8), title, font=f(23), fill=(0, 0, 0))
    di.rectangle([0, 0, W - 1, H - 1], outline=(170, 170, 170))
    sheet.paste(im, ((i % 2) * W, (i // 2) * H))
sheet.save("views_v3.png")
