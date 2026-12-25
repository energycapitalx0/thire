#!/bin/sh
# S7j — CORE OE via thire + kloud + docs + pentest trees
set -eu
ECXIOSX_PREFIX="${ECXIOSX_PREFIX:-/opt/ecxiosx}"
LOG_DIR="${ECXIOSX_LOG:-/var/lib/ecxiosx/log}"
mkdir -p "$LOG_DIR" "$ECXIOSX_PREFIX/core" \
  "$ECXIOSX_PREFIX/substrates/thire" \
  "$ECXIOSX_PREFIX/substrates/kloud" \
  "$ECXIOSX_PREFIX/substrates/docs" \
  "$ECXIOSX_PREFIX/substrates/pentest-trees" 2>/dev/null || true
TS=$(date -u +%Y-%m-%dT%H:%M:%SZ)
echo "$TS STAGE S7j BEGIN" | tee -a "$LOG_DIR/boot.log"
BASE="$(dirname "$0")/.."
for f in CORE-OE-STACKS.json UPSTREAM-PENTEST-TREES-WIRE.json; do
  [ -f "$BASE/core/$f" ] && cp -a "$BASE/core/$f" "$ECXIOSX_PREFIX/core/$f" 2>/dev/null || true
done
[ -f "$BASE/core/CORE-OE-STACKS.json" ] && cp -a "$BASE/core/CORE-OE-STACKS.json" \
  "$ECXIOSX_PREFIX/substrates/thire/" 2>/dev/null || true
[ -f "$BASE/core/UPSTREAM-PENTEST-TREES-WIRE.json" ] && cp -a "$BASE/core/UPSTREAM-PENTEST-TREES-WIRE.json" \
  "$ECXIOSX_PREFIX/substrates/pentest-trees/" 2>/dev/null || true
echo "$TS STAGE S7j OK substrates=thire,kloud,docs,pentest" | tee -a "$LOG_DIR/boot.log"
