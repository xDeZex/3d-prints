"""Stand the holder on its open (card-mouth) side: model X -> bed Z, Y -> -X, Z -> -Y (back face to the rear)."""
import sys
import numpy as np
import trimesh
m = trimesh.load(sys.argv[1], force="mesh")
T = np.eye(4); T[:3, :3] = [[0, -1, 0], [0, 0, -1], [1, 0, 0]]
m.apply_transform(T)
m.apply_translation(-m.bounds[0])
assert m.is_watertight and m.volume > 0
m.export(sys.argv[2])
print(sys.argv[2], np.round(m.extents, 2), round(m.volume, 1))
