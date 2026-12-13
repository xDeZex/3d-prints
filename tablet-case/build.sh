#!/usr/bin/env bash
# Regenerate STLs, PNGs, G-code and checks for all concepts.
# Usage: ./build.sh [stl|png|slice|check|all]   (default all)
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p stl png gcode
what=${1:-all}

scad() { openscad -o "$1" -D "part=\"$2\"" "$3" 2>&1 | grep -E "ERROR|WARNING" || true; }
png() { env -u DISPLAY -u WAYLAND_DISPLAY xvfb-run -a openscad --imgsize=1200,900 --colorscheme=Tomorrow "$@" 2>&1 | grep -E "ERROR|WARNING" || true; }

if [[ $what == stl || $what == all ]]; then
  scad stl/a_case.stl case concept_a.scad &
  scad stl/a_arm.stl arm concept_a.scad &
  scad stl/a_stand_parts.stl stand_parts concept_a.scad &
  scad stl/a_stand_tablet.stl stand_tablet concept_a.scad &
  scad stl/b_case.stl case concept_b.scad &
  scad stl/b_blade.stl blade concept_b.scad &
  scad stl/b_stand_parts.stl stand_parts concept_b.scad &
  scad stl/b_stand_tablet.stl stand_tablet concept_b.scad &
  wait
fi

if [[ $what == png || $what == all ]]; then
  for c in a b; do
    f=concept_$c.scad
    png --camera=420,-420,330,120,0,90 -D 'part="oven"' -o png/${c}_oven.png $f &
    png --camera=600,0,160,120,0,160 --projection=o -D 'part="oven"' -o png/${c}_oven_side.png $f &
    png --camera=560,-560,330,110,20,50 -D 'part="stand"' -o png/${c}_stand.png $f &
    png --camera=600,30,75,120,30,75 --projection=o -D 'part="stand"' -o png/${c}_stand_side.png $f &
    png --camera=-300,600,350,120,40,60 -D 'part="stand"' -o png/${c}_stand_back.png $f &
    png --camera=130,-190,520,130,125,0 -D 'part="plate"' -o png/${c}_plate.png $f &
    wait
  done
fi

if [[ $what == slice || $what == all ]]; then
  for p in a_case a_arm b_case b_blade; do
    sup="--duplicate 2"; [[ $p == *_case ]] && sup="--support-material"
    prusa-slicer --export-gcode --nozzle-diameter 0.4 --layer-height 0.2 --filament-type PETG \
      --filament-density 1.27 --temperature 240 --bed-temperature 80 \
      --bed-shape 0x0,260x0,260x260,0x260 --center 130,130 --gcode-flavor klipper $sup \
      -o gcode/$p.gcode stl/$p.stl > gcode/$p.log 2>&1 || { echo "slice failed: $p"; cat gcode/$p.log; }
  done
fi

if [[ $what == check || $what == all ]]; then
  python3 check.py
fi
