#!/usr/bin/env python3
"""Tell IndexNow (Bing, Yandex, Seznam, Naver...) which pages of thuha.ceovanta.com are new or changed.

Spec: https://www.indexnow.org/documentation
- The key is public by design: it is served at https://thuha.ceovanta.com/<key>.txt (public/<key>.txt).
- One POST per batch of at most 10,000 URLs, JSON body {host, key, keyLocation, urlList}.
- 200 / 202 = accepted. 400 bad request, 403 key not valid, 422 URLs not on host / key mismatch,
  429 too many requests: the script stops and records nothing, so the next run retries.

What counts as "new or changed": every <loc> in dist/sitemap-*.xml is matched to its built page
dist/<path>/index.html. The page HTML is hashed (asset hashes under /_astro/ ignored, so a CSS-only rebuild
does not resend everything). URLs whose hash is not in scripts/.indexnow-sent.json yet are sent.

Usage (after `bash scripts/build-locked.sh build`, `git push`/`bash scripts/push.sh`, and the deploy is live):
    python3 scripts/indexnow.py                 # send new/changed URLs from the built sitemap
    python3 scripts/indexnow.py --dry-run       # list what would be sent, send nothing
    python3 scripts/indexnow.py --all           # resend every URL in the sitemap
    python3 scripts/indexnow.py --url https://thuha.ceovanta.com/blog/x/ --url ...   # only these URLs
"""
import argparse
import glob
import hashlib
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone
from xml.etree import ElementTree as ET

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HOST = "thuha.ceovanta.com"
KEY = "1450cd14c30544bf7bd823fe4aec697e"
KEY_LOCATION = f"https://{HOST}/{KEY}.txt"
ENDPOINT = "https://api.indexnow.org/indexnow"
STATE = os.path.join(ROOT, "scripts", ".indexnow-sent.json")
BATCH = 10000
NS = "{http://www.sitemaps.org/schemas/sitemap/0.9}"


def sitemap_urls():
    urls = []
    for path in sorted(glob.glob(os.path.join(ROOT, "dist", "sitemap-*.xml"))):
        if path.endswith("sitemap-index.xml"):
            continue
        for url in ET.parse(path).getroot().iter(NS + "url"):
            loc = url.find(NS + "loc")
            if loc is not None and loc.text:
                urls.append(loc.text.strip())
    return list(dict.fromkeys(urls))


def page_hash(url):
    """Hash of the built page; None when the file is not in dist/ (then the URL counts as changed only once)."""
    path = url.split(HOST, 1)[-1].split("?")[0].split("#")[0].lstrip("/")
    candidates = [os.path.join(ROOT, "dist", path, "index.html"), os.path.join(ROOT, "dist", path)]
    for f in candidates:
        if os.path.isfile(f):
            html = open(f, "rb").read().decode("utf-8", "replace")
            html = re.sub(r"/_astro/[^\"'\s)]+", "/_astro/x", html)
            return hashlib.sha256(html.encode()).hexdigest()[:16]
    return "nofile"


def load_state():
    try:
        return json.load(open(STATE))
    except (FileNotFoundError, ValueError):
        return {"host": HOST, "sent": {}}


def save_state(state):
    with open(STATE, "w") as f:
        json.dump(state, f, ensure_ascii=False, indent=1, sort_keys=True)
        f.write("\n")


def check_key_file():
    try:
        with urllib.request.urlopen(urllib.request.Request(KEY_LOCATION, headers={"User-Agent": "indexnow-script"}), timeout=20) as r:
            body = r.read().decode().strip()
            return r.status == 200 and body == KEY, f"{r.status} {body[:40]!r}"
    except urllib.error.HTTPError as e:
        return False, f"HTTP {e.code}"
    except Exception as e:  # network
        return False, str(e)


def post(urls):
    body = json.dumps({"host": HOST, "key": KEY, "keyLocation": KEY_LOCATION, "urlList": urls}).encode()
    req = urllib.request.Request(ENDPOINT, data=body, method="POST",
                                 headers={"Content-Type": "application/json; charset=utf-8", "User-Agent": "indexnow-script"})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return r.status, r.read().decode("utf-8", "replace")[:300]
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode("utf-8", "replace")[:300]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--url", action="append", default=[], help="send only these URLs (repeatable)")
    ap.add_argument("--all", action="store_true", help="resend every sitemap URL")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--skip-key-check", action="store_true", help="do not fetch the live key file first")
    a = ap.parse_args()

    state = load_state()
    sent = state.setdefault("sent", {})
    if a.url:
        bad = [u for u in a.url if not u.startswith(f"https://{HOST}/")]
        if bad:
            sys.exit(f"Not on {HOST}: {bad}")
        todo = {u: page_hash(u) for u in a.url}
    else:
        urls = sitemap_urls()
        if not urls:
            sys.exit("No dist/sitemap-*.xml found. Build first: bash scripts/build-locked.sh build")
        hashes = {u: page_hash(u) for u in urls}
        todo = hashes if a.all else {u: h for u, h in hashes.items() if sent.get(u, {}).get("hash") != h}
        print(f"Sitemap: {len(urls)} URLs, new or changed: {len(todo)}")

    if not todo:
        print("Nothing to send.")
        return 0
    if a.dry_run:
        for u in todo:
            print("  ", u)
        return 0
    if not a.skip_key_check:
        ok, info = check_key_file()
        if not ok:
            sys.exit(f"Key file {KEY_LOCATION} not live ({info}). Wait for the deploy, then run again.")

    items = list(todo.items())
    now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    for i in range(0, len(items), BATCH):
        chunk = items[i:i + BATCH]
        status, text = post([u for u, _ in chunk])
        print(f"Batch {i // BATCH + 1}: {len(chunk)} URLs → HTTP {status} {text.strip()[:200]}")
        state.setdefault("log", []).append({"at": now, "urls": len(chunk), "status": status})
        state["log"] = state["log"][-50:]
        if status not in (200, 202):
            save_state(state)
            sys.exit(f"IndexNow refused the batch (HTTP {status}); nothing recorded as sent.")
        for u, h in chunk:
            sent[u] = {"hash": h, "at": now}
        save_state(state)
        if i + BATCH < len(items):
            time.sleep(2)
    print(f"Done: {len(items)} URLs accepted. State: scripts/.indexnow-sent.json")
    return 0


if __name__ == "__main__":
    sys.exit(main())
