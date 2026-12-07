"""Download the Themed outfit icons listed in manifest.json."""
from __future__ import annotations
import json
import io
import time
from pathlib import Path
from urllib.request import Request, urlopen
from PIL import Image

HERE = Path(__file__).resolve().parent
manifest = json.loads((HERE / "manifest.json").read_text(encoding="utf-8"))
for i, item in enumerate(manifest, 1):
    target = HERE / item["filename"]
    if target.exists() and target.stat().st_size > 0:
        print(f"[{i}/{len(manifest)}] Exists: {target.name}")
        continue
    request = Request(item["source"], headers={"User-Agent": "Mozilla/5.0 (compatible; ChatWidgetAvatarPack/1.0)"})
    try:
        with urlopen(request, timeout=30) as response:
            data = response.read()
        with Image.open(io.BytesIO(data)) as image:
            image.convert("RGBA").save(target, format="PNG", optimize=True)
        print(f"[{i}/{len(manifest)}] Downloaded: {target.name}")
    except Exception as exc:
        print(f"[{i}/{len(manifest)}] FAILED {item['outfit']}: {exc}")
    time.sleep(0.25)
print("Done. Copy these PNGs into the GitHub folder icon/Icon_Themed.")
