#!/usr/bin/env bash
set -euo pipefail

if [[ "$#" -lt 1 || "$#" -gt 3 ]]; then
  echo "usage: $0 OUTPUT_DIR [RENDER_DIR] [EXPECTED_PAGES]" >&2
  exit 2
fi

output_dir=$1
render_dir=""
expected_pages=""
if [[ "$#" -ge 2 ]]; then
  render_dir=$2
fi
if [[ "$#" -eq 3 ]]; then
  expected_pages=$3
fi
if [[ -n "$render_dir" ]]; then
  mkdir -p "$render_dir"
fi

for command in pdfinfo pdftotext rg; do
  if ! command -v "$command" >/dev/null 2>&1; then
    echo "Missing required command: $command" >&2
    exit 1
  fi
done
if [[ -n "$render_dir" ]] && ! command -v pdftoppm >/dev/null 2>&1; then
  echo "Missing required command: pdftoppm" >&2
  exit 1
fi

set -- "$output_dir"/*.pdf
if [[ ! -e "$1" ]]; then
  echo "No PDF files found in $output_dir" >&2
  exit 1
fi

status=0
for pdf in "$@"; do
  name=$(basename "$pdf")
  pages=$(pdfinfo "$pdf" | awk '/^Pages:/ {print $2}')
  page_size=$(pdfinfo "$pdf" | awk -F: '/^Page size:/ {sub(/^ +/, "", $2); print $2}')
  if [[ -n "$expected_pages" && "$pages" != "$expected_pages" ]]; then
    echo "FAIL pages=$pages expected=$expected_pages: $name" >&2
    status=1
  fi
  if pdftotext "$pdf" - | rg -q 'Candidate Name|candidate@example\.com|example\.com|Lorem|TODO|TBD|待确认|<<[^>]+>>'; then
    echo "FAIL placeholder text: $name" >&2
    status=1
  fi
  if [[ -n "$render_dir" ]]; then
    stem=$(basename "$name" .pdf)
    pdftoppm -png -r 150 "$pdf" "$render_dir/$stem"
  fi
  echo "CHECK pages=$pages size=$page_size: $name"
done

exit "$status"
