#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
# The native loaders, their pins and the developer "native" directory are in "skia-core-lib"
if [[ -f "$ROOT/skia-core-lib/info.rkt" ]]; then ROOT="$ROOT/skia-core-lib"
elif [[ -f "$ROOT/skia-lib/info.rkt" ]]; then ROOT="$ROOT/skia-lib"; fi
NATIVE_RKT="$ROOT/private/harfbuzz-native.rkt"
case "${1:-}" in -h|--help)
  echo 'Usage: tools/audit-harfbuzz-symbols.sh [LIBRARY]'; exit 0;; esac
[ "$#" -le 1 ] || exit 2
if [ "$#" -eq 1 ]; then
  LIB="$1"
elif [ -n "${RACKET_HARFBUZZ_LIBRARY:-}" ]; then
  LIB="$RACKET_HARFBUZZ_LIBRARY"
else
  case "$(uname -s)/$(uname -m)" in
    Darwin/*) LIB="$ROOT/native/osx/libHarfBuzzSharp.dylib" ;;
    Linux/x86_64) LIB="$ROOT/native/linux-x64/libHarfBuzzSharp.so" ;;
    Linux/aarch64|Linux/arm64) LIB="$ROOT/native/linux-arm64/libHarfBuzzSharp.so" ;;
    *) echo 'Unsupported platform; pass the library explicitly.' >&2; exit 2 ;;
  esac
fi
[ -f "$LIB" ] || { echo "Native HarfBuzz library not found: $LIB" >&2; exit 2; }
TMP="$(mktemp -d "${TMPDIR:-/tmp}/racket-harfbuzz-symbols.XXXXXX")"
trap 'rm -rf "$TMP"' EXIT INT TERM HUP
REQ="$TMP/required.txt"; EXP="$TMP/exported.txt"; MISS="$TMP/missing.txt"
normalize_nm_symbols() {
  awk -v prefix="$1" '{
    for (i = 1; i <= NF; i++) {
      symbol = $i
      sub(/\r$/, "", symbol)
      sub(/^_/, "", symbol)
      sub(/@.*/, "", symbol)
      if (symbol ~ ("^" prefix "_[[:alnum:]_]+$"))
        print symbol
    }
  }'
}
sed -nE 's/^[[:space:]]*\(define-hb-native[[:space:]]+([^[:space:])]+).*/\1/p' \
  "$NATIVE_RKT" | LC_ALL=C sort -u > "$REQ"
case "$(uname -s)" in
  Darwin)
    if command -v xcrun >/dev/null 2>&1; then xcrun nm -gjU "$LIB"; else nm -gjU "$LIB"; fi |
      normalize_nm_symbols hb | LC_ALL=C sort -u > "$EXP" ;;
  Linux)
    nm -D --defined-only "$LIB" | normalize_nm_symbols hb | LC_ALL=C sort -u > "$EXP" ;;
  *) exit 2 ;;
esac
comm -23 "$REQ" "$EXP" > "$MISS"
echo "Library: $LIB"
echo "Required define-hb-native symbols: $(wc -l < "$REQ" | tr -d ' ')"
echo "Exported symbols: $(wc -l < "$EXP" | tr -d ' ')"
if [ ! -s "$MISS" ]; then
  echo 'Missing required symbols: 0'
  echo 'HarfBuzz symbol audit passed.'
else
  echo "Missing required symbols: $(wc -l < "$MISS" | tr -d ' ')"
  cat "$MISS"
  exit 1
fi
