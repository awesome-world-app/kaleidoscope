#!/usr/bin/env python3
"""Download Kaleidoscope Prism Camera icon + screenshots into assets/.
Run once on your machine:  python3 download_assets.py
"""
import json, os, urllib.request

APP_ID = "6473702153"
OUT = os.path.join(os.path.dirname(__file__), "assets")
os.makedirs(OUT, exist_ok=True)

def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    return urllib.request.urlopen(req).read()

data = json.loads(get(f"https://itunes.apple.com/lookup?id={APP_ID}&country=us"))
app = data["results"][0]

icon = app["artworkUrl512"].replace("512x512", "1024x1024")
open(os.path.join(OUT, "icon.png"), "wb").write(get(icon))
print("saved assets/icon.png")

shots = app.get("screenshotUrls", [])
for i, url in enumerate(shots, 1):
    hi = url.replace("392x696", "1290x2796")
    try:
        blob = get(hi)
    except Exception:
        blob = get(url)
    path = os.path.join(OUT, f"screenshot-{i}.jpg")
    open(path, "wb").write(blob)
    print(f"saved {path}")

print(f"\nDone — {len(shots)} screenshots + icon downloaded.")
