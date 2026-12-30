#!/usr/bin/env python3
"""Publish one additional article per day and rebuild sitemap feeds."""
from datetime import date, datetime
import json
import xml.etree.ElementTree as ET
from pathlib import Path
from zoneinfo import ZoneInfo

BASE_URL = "https://yusufaslan1934-sys.github.io/rhsmm-site/"
TODAY = datetime.now(ZoneInfo("Europe/Istanbul")).date()
data_path = Path("data/published.json")
data = json.loads(data_path.read_text(encoding="utf-8"))
start_date = date.fromisoformat(data["start_date"])

# Seven articles are live at launch; publish one more each following day.
elapsed = max(0, (TODAY - start_date).days)
limit = min(7 + elapsed, len(data["articles"]))
data["published_ids"] = [a["id"] for a in data["articles"][:limit]]
data_path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

published = [a for a in data["articles"] if a["id"] in data["published_ids"]]
urls = [BASE_URL] + [BASE_URL + a["url"] for a in published]

namespace = "http://www.sitemaps.org/schemas/sitemap/0.9"
ET.register_namespace("", namespace)
urlset = ET.Element(f"{{{namespace}}}urlset")
for loc in urls:
    node = ET.SubElement(urlset, f"{{{namespace}}}url")
    ET.SubElement(node, f"{{{namespace}}}loc").text = loc
    ET.SubElement(node, f"{{{namespace}}}lastmod").text = TODAY.isoformat()
ET.indent(urlset, space="  ")
tree = ET.ElementTree(urlset)
for filename in ("sitemap.xml", "sitemap-alt.xml"):
    tree.write(filename, encoding="UTF-8", xml_declaration=True)

Path("sitemap.txt").write_text("\n".join(urls) + "\n", encoding="utf-8")
print(f"Published {limit}/{len(data['articles'])} articles")
print(f"Rebuilt XML and text sitemaps with {len(urls)} URLs")
