"""Stage UKVisaFolio's public files for Vercel and add Web Analytics."""

import json
import os
import re
from pathlib import Path
from shutil import copy2, copytree

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "out"
PUBLIC_FILES = (
    "404.html", "apps.html", "articles.html", "documents.html", "family.html",
    "guides.html", "index.html", "insights.html", "methods.html", "stratovisa.html",
    "article-updates.json", "llms.txt", "robots.txt", "sitemap.xml",
)
PUBLIC_DIRECTORIES = ("assets", "articles", "en", "hi", "ko", "zh-tw")
ANALYTICS_LOADER = """<script>
(() => {
    const key = "stratovisa.analytics.exclude";
    if (new URLSearchParams(location.search).get("analytics") === "off") {
        try { localStorage.setItem(key, "1"); } catch {}
        return;
    }
    try {
        if (localStorage.getItem(key) === "1" || localStorage.getItem("ukvf-nocount") === "1") return;
    } catch {}
    const script = document.createElement("script");
    script.src = ANALYTICS_SOURCE;
    document.head.appendChild(script);
})();
</script>"""


def main():
    PUBLIC.mkdir(exist_ok=True)
    for name in PUBLIC_FILES:
        copy2(ROOT / name, PUBLIC / name)
    for name in PUBLIC_DIRECTORIES:
        copytree(ROOT / name, PUBLIC / name, dirs_exist_ok=True)

    config = json.loads(os.environ.get("VERCEL_OBSERVABILITY_CLIENT_CONFIG") or "{}")
    source = config.get("analytics", {}).get("scriptSrc")
    if not source:
        return
    if not source.startswith(("/", "https://", "http://")):
        source = "/" + source

    loader = ANALYTICS_LOADER.replace("ANALYTICS_SOURCE", json.dumps(source).replace("<", "\\u003c"))
    for page in PUBLIC.rglob("*.html"):
        if page == PUBLIC / "insights.html":
            continue
        html = page.read_text(encoding="utf-8")
        updated = re.sub(r"</head>", lambda match: loader + match[0], html, count=1, flags=re.I)
        if updated != html:
            page.write_text(updated, encoding="utf-8")


if __name__ == "__main__":
    main()
