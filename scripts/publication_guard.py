"""Verify the latest due UKVisaFolio topic independently of GitHub cron."""
import concurrent.futures
import datetime as dt
import logging
import re
import xml.etree.ElementTree as ET
from urllib.request import urlopen

BASE = "https://ukvisafolio.com"
LANGS = ("", "/en", "/hi", "/ko", "/zh-tw")
REPO = "shinjisetoyama0820-byte/ukvisafolio"
JST = dt.timezone(dt.timedelta(hours=9))


def fetch(path):
    with urlopen(BASE + path, timeout=20) as response:
        if response.url.rstrip("/") != BASE + path:
            raise ValueError(response.url)
        return response.read().decode("utf-8")


def verify(day):
    locs = {node.text for node in ET.fromstring(fetch("/sitemap.xml")).findall("{*}url/{*}loc")}

    def edition(prefix):
        listing = fetch(prefix + "/articles")
        found = set()
        for link, content in re.findall(r'<li class="article-card"><a href="([^"]+)">(.*?)</a></li>', listing, re.S):
            if f'<time datetime="{day}"' not in content:
                continue
            slug = link.split("/")[-1].removesuffix(".html")
            # A separately released make-up article must not satisfy the regular slot.
            if slug == "2026-12-22-fiance-notice-proof-of-address":
                continue
            if not re.fullmatch("[a-z0-9-]+", slug):
                continue
            path = prefix + "/articles/" + slug
            if BASE + path not in locs:
                continue
            page = fetch(path)
            if (f'rel="canonical" href="{BASE}{path}"' in page and
                    day in page.partition('<p class="muted">')[2][:120]):
                found.add(slug)
        return found

    with concurrent.futures.ThreadPoolExecutor(5) as pool:
        matches = set.intersection(*pool.map(edition, LANGS))
    if not matches:
        raise ValueError(f"{day}: no common live topic in all five editions")
    logging.info("Verified %s %s", day, sorted(matches))
