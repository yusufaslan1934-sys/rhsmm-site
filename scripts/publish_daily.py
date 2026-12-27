#!/usr/bin/env python3
"""Publish one additional article per day, starting on START_DATE."""
from datetime import date
import json, os
from pathlib import Path
START_DATE = date.fromisoformat(os.environ.get("START_DATE", "2026-12-28"))
TODAY = date.today()
path = Path("data/published.json")
data = json.loads(path.read_text(encoding="utf-8"))
elapsed = max(0, (TODAY - START_DATE).days + 1)
limit = min(elapsed, len(data["articles"]))
data["published_ids"] = [a["id"] for a in data["articles"][:limit]]
path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(f"Published {limit}/{len(data['articles'])} articles")
