"""cut.py IN.stl OUT.stl HEIGHT: keep the bottom HEIGHT mm (capped) for a fit test."""
import sys, trimesh
m = trimesh.load(sys.argv[1], force="mesh")
c = trimesh.intersections.slice_mesh_plane(m, plane_normal=(0, 0, -1), plane_origin=(0, 0, float(sys.argv[3])), cap=True)
assert c.is_watertight, "cut not watertight"
c.export(sys.argv[2]); print(sys.argv[2], c.extents.round(2), round(c.volume, 1))
