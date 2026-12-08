#!/usr/bin/env bash
# Rasterise the CV PDF into page images for the /cv page (shown as clean "sheets", no PDF viewer chrome).
# Rerun after replacing public/cv/Isaac_Davis_CV.pdf:   bash scripts/render_cv.sh
set -euo pipefail
cd "$(dirname "$0")/.."
PDF=public/cv/Isaac_Davis_CV.pdf
OUT=public/cv/pages
rm -rf "$OUT"; mkdir -p "$OUT"
# 200 dpi = 1700 px wide for US Letter: sharp at 2x on a ~850 px column
pdftoppm -r 200 -png "$PDF" "$OUT/page"
# 64-colour palette PNG: text stays crisp, ~2.5x smaller than full-colour PNG
/glade/work/idavis/miniconda3/bin/python - "$OUT" <<'PY'
import glob, sys
from PIL import Image
for f in sorted(glob.glob(sys.argv[1] + "/page-*.png")):
    Image.open(f).convert("RGB").quantize(64).save(f, optimize=True)
PY
du -sh --apparent-size "$OUT"
