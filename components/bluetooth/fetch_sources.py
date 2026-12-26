#!/usr/bin/env python3
"""Restore pinned publicly licensed upstream archives next to this script.
Only download and checksum-check; do not extract or execute code."""
import hashlib
import json
from pathlib import Path
import urllib.request
import tempfile

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "archives"
OUT.mkdir(exist_ok=True)
for entry in json.loads((ROOT / "manifest.json").read_text()):
    if entry.get("status") != "original archive saved, not executed":
        print("Skip:", entry["repo"], entry["status"])
        continue
    target = OUT / entry["archive"]
    expected = entry["archive_sha256"]
    if target.exists():
        if hashlib.sha256(target.read_bytes()).hexdigest() != expected:
            raise RuntimeError(f"Existing archive checksum mismatch: {target}")
        print("Verified:", target.name)
        continue
    with tempfile.TemporaryDirectory(dir=OUT) as tmp:
        p = Path(tmp) / "download"
        h = hashlib.sha256()
        n = 0
        req = urllib.request.Request(entry["download_url"], headers={"User-Agent":"ComponentLibrary/1"})
        with urllib.request.urlopen(req, timeout=60) as r, p.open("wb") as f:
            while True:
                data = r.read(1024*1024)
                if not data:
                    break
                n += len(data)
                if n > 100*1024*1024:
                    raise RuntimeError("Archive size cap exceeded")
                h.update(data)
                f.write(data)
        if n != entry["archive_bytes"] or h.hexdigest() != expected:
            raise RuntimeError(f"Archive checksum mismatch: {entry['repo']}")
        p.replace(target)
        print("Downloaded and verified:", target.name)
