#!/usr/bin/env python3
"""Collect RSS discovery items. This is a research queue, not an auto-publisher."""
import json
import os
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCES = ROOT / "data" / "sources.json"
OUT = ROOT / "data" / "discovered.json"
UA = "Mozilla/5.0 (compatible; OshibkiKotlaResearchBot/1.0; +https://github.com/KastomRiko/oshibkikotla)"
MAX_ITEMS = 250


def load_json(path, default):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return default


def main():
    config = load_json(SOURCES, {"feeds": []})
    saved = load_json(OUT, {"items": []})
    items = {x.get("id"): x for x in saved.get("items", []) if x.get("id")}
    checked = 0

    for feed in config.get("feeds", []):
        try:
            url = urllib.parse.quote(feed["url"], safe=":/?#[]@!$&'()*+,;=~-._%")
            request = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(request, timeout=25) as response:
                raw = response.read(2_000_000)
            root = ET.fromstring(raw)
            for entry in root.findall(".//item"):
                title = (entry.findtext("title") or "").strip()
                link = (entry.findtext("link") or "").strip()
                pub_date = (entry.findtext("pubDate") or "").strip()
                if not title or not link:
                    continue
                key = link
                items[key] = {
                    "id": key,
                    "title": title[:300],
                    "url": link,
                    "published": pub_date[:100],
                    "feed": feed.get("name", "RSS"),
                    "found_at": datetime.now(timezone.utc).isoformat()
                }
                checked += 1
            print(f"OK: {feed.get('name')} — RSS обработан")
        except Exception as exc:
            print(f"WARNING: {feed.get('name')} — {type(exc).__name__}: {exc}")

        time.sleep(1)

    ordered = sorted(items.values(), key=lambda x: x.get("found_at", ""), reverse=True)[:MAX_ITEMS]
    result = {
        "updated_at": datetime.now(timezone.utc).isoformat(),
        "items": ordered
    }
    OUT.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Новых/обновлённых записей обработано: {checked}; всего в очереди: {len(ordered)}")


if __name__ == "__main__":
    main()
