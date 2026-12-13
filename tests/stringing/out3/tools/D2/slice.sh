#!/usr/bin/env bash
                                                                                                
                                                            
set -euo pipefail
[[ $# -ge 3 ]] || { sed -n 2,3p "$0" >&2; exit 2; }
model=$(realpath "$1"); fil=$2; out=$(realpath -m "$3"); shift 3
here=$(dirname "$(realpath "$0")"); p=$here/profiles
[[ -f $p/$fil.json ]] || { echo "no profile $fil" >&2; exit 2; }
name=$(basename "${model%.*}")-$fil
tmp=$(mktemp -d); trap 'rm -rf "$tmp"' EXIT
mkdir -p "$out"; cd "$tmp"
arrange="--arrange 1"
if [[ -n ${PLACE_X:-}${PLACE_Y:-} ]]; then
  [[ -n ${PLACE_X:-} && -n ${PLACE_Y:-} ]] || { echo "set both PLACE_X and PLACE_Y" >&2; exit 2; }
  python3 -I "$here/place.py" place "$model" "$tmp/placed.stl" "$PLACE_X" "$PLACE_Y" "${PLACE_ALIGN:-}" || exit 1
  model=$tmp/placed.stl; arrange="--arrange 0"
fi                                   
env -u DISPLAY -u WAYLAND_DISPLAY "$HOME/.local/opt/orcaslicer/OrcaSlicer.AppImage" \
  --datadir "$tmp/data" --load-settings "$p/machine.json;$p/process-0.20.json" --load-filaments "$p/$fil.json" \
  --curr-bed-type "Textured PEI Plate" $arrange --ensure-on-bed "$@" \
  --slice 0 --export-3mf "$name.3mf" --outputdir "$tmp/out" "$model" > "$tmp/log" 2>&1 \
  || { cat "$tmp/log" >&2; cat "$tmp/out/result.json" >&2 || true; exit 1; }
mv "$tmp/out/plate_1.gcode" "$out/$name.gcode"
mv "$tmp/out/$name.3mf" "$out/$name.3mf"
[[ ! -f $tmp/placed.stl.box ]] || python3 -I "$here/place.py" extents "$out/$name.gcode" $(cat "$tmp/placed.stl.box") >&2 || exit 1
echo "$out/$name.gcode"
