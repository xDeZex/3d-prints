#!/usr/bin/env python3
"""Render fit_test.png from fit_test_gauge.scad."""
import math, os, subprocess, tempfile
from PIL import Image, ImageDraw, ImageFont
os.chdir(os.path.dirname(os.path.abspath(__file__)))
tmp = tempfile.mkdtemp()
env = {k: v for k, v in os.environ.items() if k not in ("DISPLAY", "WAYLAND_DISPLAY")}
W, H = 1000, 750
def render(fit, cam, name):
    out = f"{tmp}/{name}.png"
    subprocess.run(["xvfb-run", "-a", "openscad", "--colorscheme=Tomorrow", "--projection=o", "-D", f'fit="{fit}"',
                    f"--imgsize={W},{H}", f"--camera={cam}", "-o", out, "fit_test_gauge.scad"], env=env, check=True, capture_output=True)
    return Image.open(out).convert("RGB")
views = [("the plate: three gauges, ID = number of holes (1 loose, 2 close, 3 press)", render("plate", "-11,27,0,0,0,0,260", "plate")),
         ("1) lower the hook over the bar, left of the standoff", render("approach", "200,12,0,65,0,145,230", "a")),
         ("2) slide it right until the plate meets the standoff", render("seated", "212,12,0,65,0,145,230", "s")),
         ("seated, seen from the standoff side (glass on the right)", render("seated", "215,12,0,90,0,90,200", "side"))]
f = lambda s: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", s)
sheet = Image.new("RGB", (2*W, 2*H), "white")
for i, (title, im) in enumerate(views):
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W-1, 40], fill=(248, 248, 248)); d.text((12, 8), title, font=f(23), fill=(0, 0, 0))
    d.rectangle([0, 0, W-1, H-1], outline=(170, 170, 170))
    if i == 3:
        d.text((12, H-70), "orange = gauge, dark grey = standoff, light grey = bar.\nA small gap over the bar is intended: measure it (0.8 mm = drop 2.5).", font=f(20), fill=(0, 0, 0))
    sheet.paste(im, ((i % 2)*W, (i//2)*H))
sheet.save("fit_test.png")
