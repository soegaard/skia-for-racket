#!/usr/bin/env bash
# Downloads a pinned native library; does not execute code from the archive.
# Compatible with macOS's system Bash 3.2. No sudo, dotnet, or compiler needed.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
LOCK="$ROOT/packaging/native-inputs.sha256"
# The native loaders, their pins and the developer "native" directory are in "skia-core-lib"
if [[ -f "$ROOT/skia-core-lib/info.rkt" ]]; then ROOT="$ROOT/skia-core-lib"
elif [[ -f "$ROOT/skia-lib/info.rkt" ]]; then ROOT="$ROOT/skia-lib"; fi
PIN="$ROOT/private/native-default-version.txt"
case "$(uname -s)-$(uname -m)" in
  Linux-aarch64|Linux-arm64) PIN="$ROOT/private/native-linux-arm64-version.txt" ;;
esac
VERSION="$(tr -d '\r\n' < "$PIN")"
printf '%s\n' "$VERSION" | grep -Eq '^[0-9]+[.][0-9]+[.][0-9]+$' || {
  echo "Invalid version pin in $PIN" >&2; exit 2;
}
ARCHIVE=""
usage() {
  printf '%s\n' 'Usage: bash tools/install-native.sh [--archive /path/to/package.nupkg]' \
    "Downloads SkiaSharp $VERSION native assets for this platform." \
    'An optional local archive is useful for offline installation.'
}
while [ "$#" -gt 0 ]; do
  case "$1" in
    --archive)
      [ "$#" -ge 2 ] || { usage >&2; exit 2; }
      ARCHIVE="$2"; shift 2 ;;
    --help|-h) usage; exit 0 ;;
    *) usage >&2; exit 2 ;;
  esac
done
case "$(uname -s)" in
  Darwin)
    RID=osx; FILE=libSkiaSharp.dylib
    PACKAGE=skiasharp.nativeassets.macos ;;
  Linux)
    FILE=libSkiaSharp.so
    # The public font-manager API relies on fontconfig for system font
    # enumeration/matching; CI installs that runtime dependency explicitly.
    PACKAGE=skiasharp.nativeassets.linux
    case "$(uname -m)" in
      x86_64) RID=linux-x64 ;;
      aarch64|arm64) RID=linux-arm64 ;;
      *) echo 'Only Linux x86-64 and ARM64 are supported by this installer.' >&2; exit 2 ;;
    esac ;;
  *) echo 'This installer supports macOS and glibc Linux only.' >&2; exit 2 ;;
esac
command -v unzip >/dev/null || { echo 'unzip is required.' >&2; exit 2; }
if [ -n "$ARCHIVE" ]; then
  [ -f "$ARCHIVE" ] || { echo "Archive does not exist: $ARCHIVE" >&2; exit 2; }
else
  command -v curl >/dev/null || { echo 'curl is required.' >&2; exit 2; }
fi
mkdir -p "$ROOT/native"
WORK="$(mktemp -d "$ROOT/native/.install.XXXXXXXX")"
trap 'rm -rf "$WORK"' EXIT
URL="https://api.nuget.org/v3-flatcontainer/$PACKAGE/$VERSION/$PACKAGE.$VERSION.nupkg"
if [ -n "$ARCHIVE" ]; then
  cp "$ARCHIVE" "$WORK/package.nupkg"
else
  printf 'Downloading %s\n' "$URL"
  curl --fail --location --proto '=https' --proto-redir '=https' \
    --retry 3 --connect-timeout 30 --max-time 600 \
    --output "$WORK/package.nupkg" "$URL"
fi
if [ -f "$LOCK" ] || [ -f "$ROOT/info.rkt" ]; then
  EXPECTED_HASH="$(awk -v name="$PACKAGE.$VERSION.nupkg" '$2 == name {print $1; count++} END {if (count != 1) exit 1}' "$LOCK")"
  if command -v shasum >/dev/null; then
    ACTUAL_HASH="$(shasum -a 256 "$WORK/package.nupkg" | awk '{print $1}')"
  else
    ACTUAL_HASH="$(sha256sum "$WORK/package.nupkg" | awk '{print $1}')"
  fi
  [ "$ACTUAL_HASH" = "$EXPECTED_HASH" ] || { echo 'Archive SHA-256 differs from the reviewed native lock.' >&2; exit 1; }
fi
unzip -tqq "$WORK/package.nupkg"
# Validate package identity/version even in offline mode. Extract fixed members
# only; never unpack archive paths onto the filesystem.
unzip -p "$WORK/package.nupkg" '*.nuspec' > "$WORK/package.nuspec"
EXPECTED_ID="$(printf '%s' "$PACKAGE" | sed 's/\./[.]/g')"
grep -Eiq "<id>[[:space:]]*$EXPECTED_ID[[:space:]]*</id>" "$WORK/package.nuspec" || {
  echo "Wrong native package; expected $PACKAGE" >&2; exit 1;
}
EXPECTED_VERSION="$(printf '%s' "$VERSION" | sed 's/\./[.]/g')"
grep -Eq "<version>[[:space:]]*$EXPECTED_VERSION[[:space:]]*</version>" "$WORK/package.nuspec" || {
  echo "Wrong native package version; expected $VERSION" >&2; exit 1;
}
MEMBER="runtimes/$RID/native/$FILE"
unzip -p "$WORK/package.nupkg" "$MEMBER" > "$WORK/$FILE"
[ -s "$WORK/$FILE" ] || { echo "Missing or empty archive member: $MEMBER" >&2; exit 1; }
chmod 755 "$WORK/$FILE"
# These hashes record exactly what was installed; they are NOT an independent
# authenticity check. Download authentication relies on HTTPS/NuGet.
if command -v shasum >/dev/null; then
  (cd "$WORK" && shasum -a 256 package.nupkg "$FILE") > "$WORK/SHA256SUMS.txt"
elif command -v sha256sum >/dev/null; then
  (cd "$WORK" && sha256sum package.nupkg "$FILE") > "$WORK/SHA256SUMS.txt"
else
  printf '%s\n' 'No SHA-256 utility was available.' > "$WORK/SHA256SUMS.txt"
fi
{
  printf 'Package: %s\nVersion: %s\nPlatform: %s\nMember: %s\n' "$PACKAGE" "$VERSION" "$RID" "$MEMBER"
  printf 'Source: %s\n' "$URL"
  [ -z "$ARCHIVE" ] || printf 'Installed from local archive: %s\n' "$ARCHIVE"
  printf '%s\n' 'The original NuGet archive is retained for licenses and provenance.'
} > "$WORK/SOURCE.txt"
DEST="$ROOT/native/$RID"
mkdir -p "$DEST"
# Stage fully before replacing any installed library. Library replacement is
# atomic on the same filesystem. Stop active renderers before reinstalling.
for item in package.nupkg package.nuspec SHA256SUMS.txt SOURCE.txt; do
  mv -f "$WORK/$item" "$DEST/$item"
done
mv -f "$WORK/$FILE" "$DEST/$FILE"
printf '\nInstalled %s\n' "$DEST/$FILE"
printf '%s\n' 'Next: racket skia-lib/tools/doctor.rkt' '      racket skia-lib/run-tests.rkt'
