#!/usr/bin/env python3
import requests
import os
import sys

# Read the LaTeX file
latex_file = "aequivalenz_umformungen.tex"
with open(latex_file, "r") as f:
    latex_code = f.read()

# Use Overleaf's compile API or similar service
# Let's try using a simple approach with a known API
api_url = "https://latex2png.com/api/convert"

try:
    response = requests.post(
        api_url,
        data={
            'latex': latex_code,
            'resolution': '300',
            'color': 'ffffff',
        },
        timeout=60
    )
    print(f"Status: {response.status_code}")
    print(f"Response: {response.text[:500]}")
except Exception as e:
    print(f"Error: {e}")
