"""Publish one topic a day, including the days the schedule missed."""

import argparse
import re
from datetime import datetime, timedelta

from publish_daily_articles import COLLECTION, EDITIONS, JST, PRIORITY, article_files, official


QA_FIELDS = ("qa_native", "qa_citation", "qa_similarity", "qa_compliance")


def ready(metadata):
    return (metadata.get("status") == "draft"
            and all(str(metadata.get(field, "")).strip().upper() == "PASS" for field in QA_FIELDS)
            and bool(metadata.get("title") and metadata.get("description") and metadata.get("last_verified_at"))
            and official(str(metadata.get("source_url", "")), uk_only=True))


def publish_file(path, meta, day):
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


def editions(stem):
    paths = []
    root = COLLECTION / f"{stem}.md"
    if root.is_file():
        paths.append(root)
    for code in EDITIONS:
        if code == "ja":
            continue
        sibling = COLLECTION / code / f"{stem}.md"
        if sibling.is_file():
            paths.append(sibling)
    return paths


def next_topics(records, limit):
    published = {path.stem for path, meta, _ in records if meta.get("status") == "published"}
    chosen = []
    for route in PRIORITY:
        for path, meta, _ in records:
            if path.parent != COLLECTION or path.stem in published or path.stem in chosen:
                continue
            if meta.get("status") != "draft" or meta.get("lang", "ja") != "ja":
                continue
            if not re.match(rf"^\d{{4}}-\d{{2}}-\d{{2}}-{route}-", path.stem):
                continue
            if not official(str(meta.get("source_url", "")), uk_only=True):
                continue
            chosen.append(path.stem)
            if len(chosen) == limit:
                return chosen
    return chosen


def missing_days(records, today):
    start = datetime(2026, 11, 29, tzinfo=JST).date()
    published_days = set()
    for _, meta, _ in records:
        raw = str(meta.get("free_publish_topic_date") or "")
        if meta.get("status") == "published" and re.fullmatch(r"\d{4}-\d{2}-\d{2}", raw):
            published_days.add(datetime.fromisoformat(raw).date())
    days = []
    day = start
    while day <= today:
        if day not in published_days:
            days.append(day.isoformat())
        day += timedelta(days=1)
    return days


def choose(records, today, retry_only):
    published = [(path, meta) for path, meta, _ in records if meta.get("status") == "published"]
    already_published = {
        (path.stem, meta.get("lang", "ja")) for path, meta in published
    }
    existing_ids = {
        (str(meta["editorial_id"]), meta.get("lang", "ja"))
        for _, meta in published if meta.get("editorial_id") is not None
    }
    active = {path.stem for path, meta in published if meta.get("free_publish_topic_date")}
    drafts = []
    for path, meta, _ in records:
        language = meta.get("lang", "ja")
        if (ready(meta) and (path.stem, language) not in already_published
                and (str(meta.get("editorial_id", "")), language) not in existing_ids):
            drafts.append((path, meta))
    catch_up = [(path, meta) for path, meta in drafts if path.stem in active]
    if retry_only:
        return catch_up
    if any(str(meta.get("free_publish_topic_date")) == today for _, meta in published):
        return catch_up
    for route in PRIORITY:
        for path, _ in drafts:
            if path.stem not in active and re.match(rf"^\d{{4}}-\d{{2}}-\d{{2}}-{route}-", path.stem):
                return catch_up + [entry for entry in drafts if entry[0].stem == path.stem]
    return catch_up


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--preview", action="store_true")
    parser.add_argument("--retry-only", action="store_true")
    args = parser.parse_args()
    today = datetime.now(JST).date()
    records = list(article_files())
    selected = list(choose(records, today.isoformat(), args.retry_only))
    days = missing_days(records, today)
    if not selected and days:
        selected = [
            (path, {"_day": day})
            for stem, day in zip(next_topics(records, len(days)), days)
            for path in editions(stem)
        ]
    if not selected:
        print("No article is waiting to publish.")
        return
    for path, meta in selected:
        day = (meta or {}).get("_day") or today.isoformat()
        print(f"{'Would publish' if args.preview else 'Publishing'} {path.relative_to(COLLECTION)} for {day}")
        if not args.preview:
            publish_file(path, meta, day)


if __name__ == "__main__":
    main()
