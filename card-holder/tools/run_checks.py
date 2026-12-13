import sys, time
sys.path.insert(0, "/tmp/card-holder-work/model")
import trimesh
import holder as h
import checks
from cadtools import validity_report
t = time.time()
part, pp = h.build_holder(), h.build_print_holder()
for name, shape, stl in (("functional", part, "badge_holder"), ("print tied", pp, "badge_holder_print_tied")):
    r = validity_report(shape, 1.27)
    m = trimesh.load(f"/tmp/card-holder-src/print/{stl}.stl", force="mesh")
    print(f"INFO {name}: built volume {r['volume_mm3']:.1f} mm3 bbox {[round(v, 2) for v in r['bounding_box_size_mm']]}; repo STL volume {m.volume:.1f} bbox {[round(v, 2) for v in m.extents]}")
print(f"INFO slots: display gap {h.DISPLAY_Z1 - h.DISPLAY_Z0:.3f}, stored gap {h.STORED_Z1 - h.STORED_Z0:.3f}, key pocket depth {h.DISPLAY_Z0 - h.KEY_Z0:.3f} width {h.KEY_POCKET_Y1 - h.KEY_POCKET_Y0:.3f} length {2 * h.KEY_POCKET_HALF:.3f}, card pocket {h.POCKET_HEIGHT:.2f} x {h.STOP_X - h.MOUTH_X:.2f}; Z planes stored {h.STORED_Z0:.2f}-{h.STORED_Z1:.2f}, key {h.KEY_Z0:.2f}-{h.DISPLAY_Z0:.2f}, display {h.DISPLAY_Z0:.2f}-{h.DISPLAY_Z1:.2f}, thickness {h.THICKNESS:.2f}")
checks.run_checks(part, pp, h.seated_cards(), h.seated_key())
print(f"INFO took {time.time() - t:.0f}s")
