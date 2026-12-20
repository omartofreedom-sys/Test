#!/bin/bash
# Fetch the caption fonts (SIL OFL) from npm and convert woff2 -> TTF for libass.
# usage: setup_fonts.sh <dest_dir>  -> Oswald-600.ttf ("Oswald SemiBold"), Oswald-700.ttf ("Oswald" bold), PlayfairDisplay-400.ttf (upright), PlayfairDisplay-Italic.ttf (legacy)
# needs: npm, python3 fonttools + brotli
set -e
DEST=$(realpath -m "${1:-fonts/ttf}"); mkdir -p "$DEST"; T=$(mktemp -d)
( cd "$T" && npm pack @fontsource/oswald @fontsource/playfair-display >/dev/null 2>&1 && for f in *.tgz; do mkdir "${f%.tgz}" && tar xzf "$f" -C "${f%.tgz}"; done )
conv(){ python3 -c "from fontTools.ttLib import TTFont; f=TTFont('$1'); f.flavor=None; f.save('$2')"; }
conv "$T"/fontsource-oswald-*/package/files/oswald-latin-600-normal.woff2 "$DEST/Oswald-600.ttf"
conv "$T"/fontsource-oswald-*/package/files/oswald-latin-700-normal.woff2 "$DEST/Oswald-700.ttf"
conv "$T"/fontsource-playfair-display-*/package/files/playfair-display-latin-400-normal.woff2 "$DEST/PlayfairDisplay-400.ttf"   # upright accent (captions since Dec 20: no italics)
conv "$T"/fontsource-playfair-display-*/package/files/playfair-display-latin-400-italic.woff2 "$DEST/PlayfairDisplay-Italic.ttf"   # only for re-editing pre-Dec-20 posts
rm -rf "$T"; ls "$DEST"
