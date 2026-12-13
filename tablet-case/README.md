# Tablet case with oven hooks / table stand — DRAFT

Lenovo Tab TB311FU (10.1"), landscape. Built on unconfirmed dimensions: every number is a
parameter at the top of `common.scad` (shared) or of the concept file. Nothing here is test-printed.

## Shared case (both concepts)

- Frame that grips both long edges and the four corners with a 3.5 mm front lip; screen fully free.
- Left short edge: open except 30 mm at each corner (ports). Right short edge: open; the tablet
  slides in from the right and passes a ~0.3 mm/side snap where the wall follows the corner curve (`catch_dx`).
- Both long edges: two 60 mm windows each (`long_win`) for volume/mic/microSD; position unknown.
- Back: open. Only a 14/20 mm rim along the long edges, two 30 mm spines under the hooks, and nothing
  within 35 mm of either short edge, so a camera bump in any corner is free.
- Two stand-off pads on the bottom rim keep the case parallel to the glass.
- Printed face-down (front lip on the bed) with supports under the back rim/spines.

Why no fixed hooks: the bar is in front of the screen plane, so any rigid hook projects toward the
viewer; as table feet those are in front of the tablet and cannot hold it leaning back (with the
case flipped, CoM sits behind the rear contact for any tilt over ~3°). Hence movable hooks.

Why the hook leg runs up flat against the glass: a round bar is a pivot. The tablet's CoM is
~25 mm behind the bar centre, so it would swing bottom-out unless part of the hook bears on the
glass above the bar centre. Both concepts do that; the mouth opens down-back and the front lip
wraps 45° under the bar, so a straight lift does not unhook it (lift and pull forward does).

## Concept A — swing arms (`concept_a.scad`)

Two arms on M4 pivots (M4x25 bolt + nyloc, tightened for friction) in clevises 25 mm below the top edge.
- Oven: arms point up behind the case, hooks over the bar. Glass stand-off 10.6 mm.
- Stand: turn the case upside down (the screen auto-rotates), swing the arms back 143.8° until they hit the
  printed stop; the hook heads are the feet. The table load pushes the arm into the stop.
- Pros: nothing to lose, widest footprint (73.5 mm), most stable. Cons: needs 2 bolts/nuts;
  stop sits close to the pivot (high local load); case is used upside down in stand mode.

## Concept B — reversible slide-in blades (`concept_b.scad`)

Two blades in one-sided dovetail rails (30° locking flank, 45° print flank). No hardware.
- Oven: slide the blade down into the rail from the top edge until its stop block sits on the rail end.
- Stand: turn the blade over front-to-back and slide it up into the rail from the bottom end;
  the hook head behind the case is the foot. Case stays right way up.
- Pros: no hardware, simplest, removable. Cons: footprint only 49 mm, tips back at ~0.7 N
  at the top edge; blades can be lost; rail fit depends on printer tolerance (`t_clr`).

## Stand stability (viewing angle 65° from the table, `view_angle`)

From `check.py` on the posed STLs (printed parts' CoM from mesh, mass from the slicer; tablet 450 g uniform):

| | footprint depth | CoM to front edge / to rear foot | tip angle fwd / back | push at top edge (149 mm) to tip back |
|---|---|---|---|---|
| A | 73.5 mm | 30.4 / 43.1 mm | 23° / 31° | 1.5 N |
| B | 49.2 mm | 29.2 / 20.1 mm | 22° / 16° | 0.7 N |

Tablet mass 425-480 g changes these by under 0.1 N. A screen tap is roughly 0.5-1 N, lower on the
screen (less leverage): A is comfortable, B is marginal for touching near the top edge.

## Slice results

PrusaSlicer 2.9 CLI defaults (no SPARKX i7 profile; Klipper machine will likely be faster), PETG, 0.4 nozzle, 0.2 mm layers.

| part | qty | supports | time | filament |
|---|---|---|---|---|
| `a_case` | 1 | yes | 5h 18m | 63.9 g |
| `a_arm` (both in one job) | 2 | no | 1h 25m | 19.0 g |
| `b_case` | 1 | yes | 5h 07m | 65.1 g |
| `b_blade` (both in one job) | 2 | no | 1h 58m | 27.7 g |

Totals: A ≈ 6h 43m, 83 g (+2× M4x25 + nyloc); B ≈ 7h 06m, 93 g. Each case plus its two hooks also fits
on one 260 mm plate (see `png/*_plate.png`). All STLs watertight; the case is 232 x 160 x 22 mm.

## Measure before printing (parameters)

Tablet (calipers, once it arrives):
- `tab_w`, `tab_h`, `tab_t` (PSREF 235.7 x 154.5 x 7.5) — the snap fit and lip depend on these.
- `tab_r` corner radius (guess 10).
- Camera bump position/size (bump 9.4 mm total); must fall inside the back openings (corners are open).
- Button, port, mic, speaker positions: `long_win`, `corner_keep`, and which short edge carries USB-C
  (insertion side is the right end; swap if the cable must go left).
- Screen bezel width (lip overlap `lip_w` 3.5 mm must stay off the active area).
- Mass (425-480 g).

Oven (ruler, not photo):
- `bar_d` bar diameter (16.3 ± 0.8) — the hook has 1.35 mm radial play (`hook_ri` 9.5).
- `bar_gap` bar back to glass (29 ± 1.5) — sets where the hook sits; too small and the leg cannot reach the glass.
- `bar_above` free space above the bar (29; the hook rises 5 mm above the bar top).
- Bar length between brackets (430; hooks are 140 mm apart, `hook_dx`).
- Whether the glass is flat where the leg and pads touch.

Printer: bed size `bed` (assumed 260 x 260), and a tolerance test for `t_clr` (B) and `pin_d` (A).

## Assumptions

- Tablet hangs below the bar, back toward the glass, landscape; oven never used while it hangs.
- Case top edge 12 mm below the bar (`g_b`), enough to lift the hook over the bar when hanging it.
- Uniform-density CoM; table friction holds the feet; PETG at 240/80.
- Stand mode for A is upside down (auto-rotate must be on).

## Regenerate

```
./build.sh          # all: STLs, PNGs, G-code, checks
./build.sh stl|png|slice|check
```

Edit parameters in `common.scad` / `concept_*.scad`. Each `.scad` takes `-D 'part="..."'`:
`case`, `arm`/`blade` (print orientation), `oven`, `stand`, `plate`, `stand_parts`, `stand_tablet`.
The A stand angle (`psi_s`) and the B rail start (`u_r0`) are derived from `view_angle`, so changing the
angle moves the stop and rail automatically. Rendering uses `xvfb-run` headless.

Files: `png/{a,b}_{oven,oven_side,stand,stand_side,stand_back,plate}.png`, `stl/`, `gcode/`.
