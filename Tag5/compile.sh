#!/bin/bash
set -e

# Read LaTeX content
LATEX_CONTENT=$(cat aequivalenz_umformungen.tex)

# URL encode the content
ENCODED=$(printf '%s' "$LATEX_CONTENT" | jq -sRr @uri)

# Try using a different API endpoint
echo "Attempting compilation..."
curl -X POST \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "code=$ENCODED" \
  -D headers.txt \
  -o aequivalenz_umformungen.pdf \
  "https://latexonline.cc/compile" 2>&1

echo ""
echo "=== Response headers ==="
cat headers.txt

echo ""
echo "=== File info ==="
file aequivalenz_umformungen.pdf
ls -lh aequivalenz_umformungen.pdf

echo ""
echo "=== First 500 bytes ==="
head -c 500 aequivalenz_umformungen.pdf
