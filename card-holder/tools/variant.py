"""variant.py NAME key=value ... : copy of slice.sh + profiles with process overrides, in variants/NAME/."""
import json, shutil, sys
from pathlib import Path
base = Path(__file__).parent
name, pairs = sys.argv[1], sys.argv[2:]
d = base / "variants" / name
if d.exists():
    shutil.rmtree(d)
shutil.copytree(base / "profiles", d / "profiles")
shutil.copy2(base / "slice.sh", d / "slice.sh")
p = d / "profiles" / "process-0.20.json"
cfg = json.loads(p.read_text())
for kv in pairs:
    k, v = kv.split("=", 1)
    assert k in cfg, f"unknown key {k}"
    cfg[k] = v
p.write_text(json.dumps(cfg, indent=1))
print(d / "slice.sh")
