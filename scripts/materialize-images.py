#!/usr/bin/env python3
"""Decode committed base64 JPEGs into assets/img for GitHub Pages."""
from __future__ import annotations

import base64
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "assets" / "img-b64"
DST = ROOT / "assets" / "img"
DST.mkdir(parents=True, exist_ok=True)

written = 0
for src in sorted(SRC.glob("*.jpg.b64")):
    out = DST / src.name[: -len(".b64")]
    payload = base64.b64decode(src.read_text().strip())
    if not out.exists() or out.read_bytes() != payload:
        out.write_bytes(payload)
        written += 1
    print(f"ok {out.relative_to(ROOT)} ({out.stat().st_size} bytes)")

print(f"materialized {written} new/changed files")
