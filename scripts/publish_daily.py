#!/usr/bin/env python3
"""Publish one additional article per day and rebuild the XML sitemap."""
from datetime import date
import json
import os
import xml.etree.ElementTree as ET
from pathlib import Path

BASE_URL = "https://yusufaslan1934-sys.github.io/rhsmm-site/"
START_DATE = date.fromisoformat(os.environ.get("START_DATE", "2026-12-27"))
TODAY = date.today()

data_path = Path("data/published.json")
data = json.loads(data_path.read_text(encoding="utf-8"))

elapsed = max(0, (TODAY - START_DATE).days + 1)
limit = min(elapsed, len(data["articles"]))
data["published_ids"] = [article["id"] for article in data["articles"][:limit]]
data_path.write_text(
    json.dumps(data, ensure_ascii=False, indent=2) + "\n",
    encoding="utf-8",
)

# Build a standards-compliant sitemap containing only published pages.
namespace = "http://www.sitemaps.org/schemas/sitemap/0.9"
ET.register_namespace("", namespace)
urlset = ET.Element(f"{{{namespace}}}urlset")
published = [a for a in data["articles"] if a["id"] in data["published_ids"]]
urls = [{"loc": BASE_URL}]
urls.extend({"loc": BASE_URL + article["url"]} for article in published)

for item in urls:
    url = ET.SubElement(urlset, f"{{{namespace}}}url")
    ET.SubElement(url, f"{{{namespace}}}loc").text = item["loc"]
    ET.SubElement(url, f"{{{namespace}}}lastmod").text = TODAY.isoformat()

ET.indent(urlset, space="  ")
tree = ET.ElementTree(urlset)
tree.write("sitemap.xml", encoding="UTF-8", xml_declaration=True)

print(f"Published {limit}/{len(data['articles'])} articles")
print(f"Rebuilt sitemap with {len(urls)} URLs")
