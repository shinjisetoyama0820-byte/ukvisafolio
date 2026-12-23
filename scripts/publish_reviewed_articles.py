"""Publish at most one new topic per Japan calendar day."""

import argparse
import os
import re
from datetime import datetime

from publish_daily_articles import COLLECTION, JST, PRIORITY, article_files, official


QA_FIELDS = ("qa_native", "qa_citation", "qa_similarity", "qa_compliance")


def ready(metadata):
    return (metadata.get("status") == "draft"
            and all(str(metadata.get(field, "")).strip().upper() == "PASS" for field in QA_FIELDS)
            and bool(metadata.get("title") and metadata.get("description") and metadata.get("last_verified_at"))
            and official(str(metadata.get("source_url", "")), uk_only=True))


def publish_file(path, day):
    front, body = path.read_text(encoding="utf-8").split("\n---\n", 1)
    front, status_count = re.subn(r"(?m)^status:[^\n]*$", "status: published", front)
    front, date_count = re.subn(r"(?m)^date:[^\n]*$", f'date: "{day}"', front)
    if status_count != 1 or date_count != 1:
        raise ValueError(f"Expected one status and date in {path.name}")
    if re.search(r"(?m)^free_publish_topic_date:", front):
        front = re.sub(r"(?m)^free_publish_topic_date:[^\n]*$", f'free_publish_topic_date: "{day}"', front)
    else:
        front += f'\nfree_publish_topic_date: "{day}"'
    path.write_text(front + "\n---\n" + body, encoding="utf-8")


def choose(records, today, retry_only):
    published = [(path, meta) for path, meta, _ in records if meta.get("status") == "published"]
    already_published = {(path.stem, meta.get("lang", "ja")) for path, meta in published}
    existing_ids = {
        (str(meta["editorial_id"]), meta.get("lang", "ja"))
        for _, meta in published if meta.get("editorial_id") is not None
    }
    active = {
        path.stem: str(meta["free_publish_topic_date"])
        for path, meta in published if meta.get("free_publish_topic_date")
    }
    drafts = {}
    if today is None:
        return []
    publication_date = today.isoformat()
    for path, meta, _ in records:
        language = path.parent.name if path.parent != COLLECTION else meta.get("lang", "ja")
        scheduled = str(meta.get("free_publish_topic_date") or meta.get("date"))
        if path.stem not in active and scheduled != publication_date:
            continue
        if (not meta.get("editorial_extra_publication") and ready(meta) and (path.stem, language) not in already_published
                and (str(meta.get("editorial_id", "")), language) not in existing_ids):
            drafts.setdefault(path.stem, []).append(path)

    selected = [(path, active[stem]) for stem, paths in drafts.items() if active.get(stem) == publication_date for path in paths]
    if retry_only or publication_date in active.values():
        return selected
    candidates = (
        stem for route in PRIORITY for stem in drafts
        if stem not in active and re.match(rf"^\d{{4}}-\d{{2}}-\d{{2}}-{route}-", stem)
    )
    next_topic = next(candidates, None)
    if next_topic is not None:
        selected.extend((path, publication_date) for path in drafts[next_topic])
    return selected


def due_day(current):
    return current.date() if current.hour >= 20 else None


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--preview", action="store_true")
    parser.add_argument("--retry-only", action="store_true")
    args = parser.parse_args()
    current = datetime.now(JST)
    records = list(article_files())
    day = current.date() if args.preview else due_day(current)
    if day is None:
        print("Outside the 20:00 to midnight publication window in Japan")
        return
    if os.getenv("GITHUB_OUTPUT"):
        with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as output:
            print(f"day={day}", file=output)
    selected = choose(records, day, args.retry_only)
    print(f"Checking publication slot {day}")
    if not selected:
        print("No article is waiting to publish.")
        return
    for path, day in selected:
        print(f"{'Would publish' if args.preview else 'Publishing'} {path.relative_to(COLLECTION)} for {day}")
        if not args.preview:
            publish_file(path, day)


if __name__ == "__main__":
    main()
