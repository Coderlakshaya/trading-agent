"""Fetch market headlines from RSS feeds listed in sources.json into journal/news_cache.json."""
import json
import re
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCES = Path(__file__).with_name("sources.json")
OUT = ROOT / "journal" / "news_cache.json"


def fetch(url: str) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": "market-news-reader/1.0"})
    with urllib.request.urlopen(req, timeout=15) as r:
        return r.read()


def parse(xml_bytes: bytes, source: str):
    root = ET.fromstring(xml_bytes)
    for item in root.iter("item"):
        title = (item.findtext("title") or "").strip()
        summary = re.sub(r"<[^>]+>", "", item.findtext("description") or "").strip()[:300]
        yield {"source": source, "title": title, "summary": summary,
               "published": item.findtext("pubDate") or "", "link": item.findtext("link") or ""}


def main():
    items = []
    for s in json.loads(SOURCES.read_text()):
        try:
            items.extend(parse(fetch(s["url"]), s["name"]))
            print(f"ok   {s['name']}")
        except Exception as e:  # feeds change/break often; keep going
            print(f"FAIL {s['name']}: {e}")
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(json.dumps(items, indent=1))
    print(f"saved {len(items)} headlines -> {OUT}")


if __name__ == "__main__":
    main()
