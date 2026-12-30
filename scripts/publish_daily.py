#!/usr/bin/env python3
"""Publish one additional article per day and rebuild the XML sitemap."""
from datetime import date, datetime, timezone
import json
import xml.etree.ElementTree as ET
from pathlib import Path
from zoneinfo import ZoneInfo

BASE_URL = "https://yusufaslan1934-sys.github.io/rhsmm-site/"
TODAY = datetime.now(ZoneInfo("Europe/Istanbul")).date()

data_path = Path("data/published.json")
data = json.loads(data_path.read_text(encoding="utf-8"))
start_date = date.fromisoformat(data["start_date"])

# The first seven articles are released together; thereafter release one per day.
elapsed = max(0, (TODAY - start_date).days)
limit = min(7 + elapsed, len(data["articles"]))
data["published_ids"] = [article["id"] for article in data["articles"][:limit]]
data_path.write_text(
    json.dumps(data, ensure_ascii=False, indent=2) + "\n",
    encoding="utf-8",
)

namespace = "http://www.sitemaps.org/schemas/sitemap/0.9"
ET.register_namespace("", namespace)
urlset = ET.Element(f"{{{namespace}}}urlset")
published = [a for a in data["articles"] if a["id"] in data["published_ids"]]
urls = [BASE_URL] + [BASE_URL + article["url"] for article in published]

for loc in urls:
    url = ET.SubElement(urlset, f"{{{namespace}}}url")
    ET.SubElement(url, f"{{{namespace}}}loc").text = loc
    ET.SubElement(url, f"{{{namespace}}}lastmod").text = TODAY.isoformat()

ET.indent(urlset, space="  ")
ET.ElementTree(urlset).write(
    "sitemap.xml", encoding="UTF-8", xml_declaration=True
)
print(f"Published {limit}/{len(data['articles'])} articles")
print(f"Rebuilt sitemap with {len(urls)} URLs")
