# skia-native-x86_64-linux-1 — native generation 1

This package redistributes unmodified binaries from the [SkiaSharp project](https://github.com/mono/SkiaSharp).
Original licenses and third-party notices are included in licenses/.
Publication awaits the full manual release gate and separate authorization.
This product includes DNG technology under license by Adobe Systems Incorporated.
Portions of this software are copyright The FreeType Project (www.freetype.org). All rights reserved.
Ordinary Linux requires OS fontconfig and glibc >= 2.27; natipkg support is declared in info.rkt.
On natipkg the lazy loader materializes the verified fontconfig template with declared font/cache paths in the addon font cache.
It selects that file in the native process environment unless FONTCONFIG_FILE is already set. Native library bytes remain unmodified.
