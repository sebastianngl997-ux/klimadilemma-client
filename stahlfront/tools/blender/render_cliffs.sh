#!/bin/sh
# Rendert alle Felswand-Streifen nach assets/gen/ter_cliff_<seite>_<klima>.png
D=$(cd "$(dirname "$0")" && pwd);OUT="$D/../../assets/gen";T=${TMPDIR:-/tmp}
for th in wueste gras winter; do for k in s n e w; do
 blender -b -P "$D/cliff_strips.py" -- $k $th "$T/cl_${k}_$th.png" >/dev/null 2>&1
 python3 "$D/strip_post.py" "$T/cl_${k}_$th.png.raw.png" $k "$OUT/ter_cliff_${k}_$th.png" && echo "$k $th"
done; done
