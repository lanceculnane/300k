#!/usr/bin/env bash
# Builds a working folder (copies, so scripts never overwrite data/) (work/) with the layout the scripts expect:
#   clean/ master/ figs/ reports/ scripts/
# Run from the repo root:  bash scripts/setup_workdir.sh
# Then:  cd work && python3 scripts/paper1_fig1.py   (etc.)
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
W="$ROOT/work"; mkdir -p "$W"/{clean,master,figs,reports}
ln -sfn "$ROOT/scripts" "$W/scripts"
ln -sfn "$ROOT/data/raw" "$W/raw"   # read-only inputs for the parse_* scripts (they write to clean/, never raw/)
link_or_unzip () {  # $1 = source dir, $2 = target dir
  for f in "$1"/*; do
    b="$(basename "$f")"
    if [[ "$b" == *.csv.gz ]]; then gunzip -c "$f" > "$2/${b%.gz}"; else cp "$f" "$2/$b"; fi
  done
}
link_or_unzip "$ROOT/data/clean" "$W/clean"
link_or_unzip "$ROOT/data/processed" "$W/master"
(cd "$W" && python3 scripts/harmonize_units.py >/dev/null)   # rebuild harmonised units (clean/*_units.csv) from the cleaned inputs
cp "$W/master/paper1_fig6_regressions.csv" "$W/reports/paper1_fig6_regressions.csv"
echo "work/ ready. cd work && python3 scripts/<script>.py"
