# 3D prints

OpenSCAD and Python sources for small 3D-printed parts, plus the slicer settings and test
scripts used to print them on a Creality SPARKX i7 (PETG/PLA, 0.4 mm nozzle).
Generated output (G-code, 3MF, renders, exported STLs) is not tracked; rebuild it from the sources.

- `oven-holder/`: clamp that holds a tablet on an oven door handle (several design iterations).
- `tablet-case/`: draft tablet case with hooks / table stand, two concepts (not test-printed).
- `card-holder/`: print preparation (orientation, variants, slicing) of the card holder from
  https://github.com/xDeZex/card-holder; `src/` holds its STLs.
- `tests/`: stringing and first-layer test models and slicing scripts.
- `first-print/`: a 20 mm calibration cube.

Some scripts still point at temporary working paths (`/tmp/...`) and need adjusting before use.

## Third-party content

- Slicer profiles (`*/profiles/*.json`, `card-holder/profiles-card/*.json`) are Creality vendor
  profiles from OrcaSlicer v2.5.3 (`resources/profiles/Creality/`,
  https://github.com/OrcaSlicer/OrcaSlicer), flattened (inherits chain merged); the README next to
  each set lists any values that were changed. OrcaSlicer is licensed under the GNU AGPL v3.0; these
  files are distributed under that license, see `LICENSES/AGPL-3.0-OrcaSlicer.txt`.
- The first test print was 3DBenchy (https://www.3dbenchy.com); its model file is not included here.

## License

No license has been chosen yet for the original designs and scripts in this repository.
