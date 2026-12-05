#!/bin/sh
# Exports every diagram to PDF (one page per sheet, cropped to the drawing) and
# regenerates the README images in capturas/.
#
# Needs draw.io desktop, xvfb-run and pdftoppm (poppler-utils). The release
# workflow installs them on Ubuntu; locally it is easiest inside Docker.
#
#     sh exportar.sh [carpeta de salida]      (default: salida/)
set -eu

cd "$(dirname "$0")"
OUT="${1:-salida}"
mkdir -p "$OUT/pdf" capturas

drawio_pdf() {
    # A big sheet can take a while; a hung export must fail, not block the CI.
    timeout 300 xvfb-run -a drawio --no-sandbox --disable-gpu \
        --export --format pdf --all-pages --crop --output "$2" "$1" >/dev/null 2>&1
    test -s "$2" || { echo "No se pudo exportar $1" >&2; exit 1; }
}

for file in */*.drawio; do
    name=$(printf '%s' "$file" | tr / _ | sed 's/\.drawio$//')
    drawio_pdf "$file" "$OUT/pdf/$name.pdf"
    pages=$(grep -o '<diagram ' "$file" | wc -l)
    exported=$(pdfinfo "$OUT/pdf/$name.pdf" | awk '/^Pages:/ {print $2}')
    if [ "$pages" -ne "$exported" ]; then
        echo "$file: $pages hojas en draw.io, $exported paginas en el PDF" >&2
        exit 1
    fi
    echo "$file -> $OUT/pdf/$name.pdf ($exported pag.)"
done

# README images: whole sheets that read well at that size, plus the phone
# state machine cropped out of its sheet (-x -y -W -H in pixels at -r dpi).
pdf="$OUT/pdf"
capture() {
    # capture <pdf> <page> <dpi> <name> [pdftoppm crop options]
    src=$1 page=$2 dpi=$3 name=$4
    shift 4
    pdftoppm -png -singlefile -r "$dpi" -f "$page" -l "$page" "$@" "$pdf/$src.pdf" "capturas/$name"
}
capture 5-realizacion-de-casos-de-uso_las-leonas-diagrama-de-clases 1 100 las-leonas-clases
capture 2-diagrama-de-clases_clilab 1 100 clilab-clases -x 0 -y 225 -W 901 -H 664
capture 4-maquina-de-estados_maquinas-de-estados 1 110 telefono-estados -x 935 -y 495 -W 1347 -H 633
capture 6-patrones_feeds-factory-method 1 100 feeds-factory-method
ls -la capturas
