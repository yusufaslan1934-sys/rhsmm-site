#!/usr/bin/env python3
from datetime import date, datetime, timezone
import json, os
from pathlib import Path
start=date.fromisoformat(os.getenv("START_DATE","2026-12-28"))
today=date.today()
p=Path("data/published.json")
d=json.loads(p.read_text(encoding="utf-8"))
elapsed=max(0,(today-start).days+1)
limit=min(elapsed,len(d["articles"]))
d["published_ids"]=[a["id"] for a in d["articles"][:limit]]
p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+"\\n",encoding="utf-8")
base="https://yusufaslan1934-sys.github.io/rhsmm-site/"
urls=[base]+[base+a["url"] for a in d["articles"] if a["id"] in d["published_ids"]]
stamp=datetime.now(timezone.utc).date().isoformat()
xml='<?xml version="1.0" encoding="UTF-8"?>\\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\\n'
for u in urls: xml+=f'  <url><loc>{u}</loc><lastmod>{stamp}</lastmod></url>\\n'
xml+='</urlset>\\n'
Path("sitemap.xml").write_text(xml,encoding="utf-8")
print(f"Published {limit}/{len(d['articles'])} articles")
