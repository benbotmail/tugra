#!/usr/bin/env python3
import requests
import json
import os
import time

latex_file = "aequivalenz_umformungen.tex"

# Read LaTeX file
with open(latex_file, "r") as f:
    latex_code = f.read()

# Try different compilation services
services = [
    {
        "name": "latex2pdf.io",
        "url": "https://latex2pdf.io/api/compile",
        "method": "POST",
        "params": {"latex": latex_code, "filename": latex_file}
    },
    {
        "name": "compilepdf",
        "url": "https://api.compilepdf.com/v1/compile",
        "method": "POST",
        "params": {"latex": latex_code}
    }
]

for service in services:
    print(f"Trying {service['name']}...")
    try:
        if service['method'] == "POST":
            response = requests.post(service['url'], json=service['params'], timeout=60)
            print(f"Status: {response.status_code}")
            print(f"Headers: {response.headers}")
            print(f"Response: {response.text[:500]}")

            if response.status_code == 200:
                # Check if response is PDF
                content_type = response.headers.get('Content-Type', '')
                print(f"Content-Type: {content_type}")

                if 'pdf' in content_type.lower():
                    # Save PDF
                    with open("aequivalenz_umformungen.pdf", "wb") as f:
                        f.write(response.content)
                    print("PDF saved successfully!")
                    break
                elif 'application/json' in content_type:
                    # Maybe JSON with download URL
                    data = response.json()
                    print(f"JSON response: {data}")
                    if 'url' in data or 'download' in data:
                        download_url = data.get('url') or data.get('download')
                        pdf_response = requests.get(download_url, timeout=60)
                        if pdf_response.status_code == 200:
                            with open("aequivalenz_umformungen.pdf", "wb") as f:
                                f.write(pdf_response.content)
                            print("PDF downloaded successfully!")
                            break
    except Exception as e:
        print(f"Error with {service['name']}: {e}")
        continue
else:
    print("All services failed. Trying last resort...")
    # Try very simple approach - use cloudconvert or similar
    print("You may need to compile LaTeX manually or install texlive")
