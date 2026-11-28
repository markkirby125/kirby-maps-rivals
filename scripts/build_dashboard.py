#!/usr/bin/env python3
"""Inject Maps Rivals JSON into assets/dashboard-template.html."""

from __future__ import annotations

import datetime as _dt
import json
import re
import sys
from pathlib import Path

MARKER = '<script id="mr-data" type="application/json">/*__MAPS_RIVALS_DATA__*/</script>'
REQUIRED_TOP_KEYS = ("meta", "businesses", "signals", "suburbs")


def _slugify(value: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")
    return slug or "business"


def _default_output_path(data: dict) -> Path:
    meta = data.get("meta") or {}
    run_date = _slugify(str(meta.get("run_date") or _dt.date.today().isoformat()))
    you = next((b for b in data.get("businesses", []) if b.get("id") == "you"), None)
    if you and you.get("name"):
        label = you["name"]
    else:
        label = f"{meta.get('service', '')} {meta.get('place', '')}".strip() or "blueprint"
    return Path(f"maps-rivals-{_slugify(label)}-{run_date}.html")


def build_dashboard(data_path: Path, out_path: Path | None = None) -> Path:
    skill_root = Path(__file__).resolve().parent.parent
    template_path = skill_root / "assets" / "dashboard-template.html"

    template = template_path.read_text(encoding="utf-8")
    if MARKER not in template:
        raise ValueError(f"Template marker not found in {template_path}")

    data = json.loads(data_path.read_text(encoding="utf-8"))
    missing = [k for k in REQUIRED_TOP_KEYS if k not in data]
    if missing:
        raise ValueError(f"Missing required top-level JSON keys: {', '.join(missing)}")

    serialized = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
    replacement = f'<script id="mr-data" type="application/json">{serialized}</script>'
    rendered = template.replace(MARKER, replacement, 1)

    target = out_path or _default_output_path(data)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(rendered, encoding="utf-8")
    return target


def main(argv: list[str]) -> int:
    if len(argv) < 2 or len(argv) > 3:
        print("Usage: python3 scripts/build_dashboard.py <data.json> [output.html]", file=sys.stderr)
        return 2
    data_path = Path(argv[1])
    out_path = Path(argv[2]) if len(argv) == 3 else None
    written = build_dashboard(data_path, out_path)
    print(written)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
