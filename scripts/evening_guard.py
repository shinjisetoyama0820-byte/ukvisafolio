"""Back up delayed cron runs without requiring an awake editorial PC."""
import datetime as dt
import subprocess
import time

from publication_guard import JST, REPO, verify


def now():
    return dt.datetime.now(JST)


def dispatch():
    subprocess.run([
        "gh", "workflow", "run", "daily-articles.yml", "--repo", REPO,
        "--ref", "main", "-f", "preview=false", "-f", "retry_only=false",
    ], check=True, timeout=45)


def run():
    start = now()
    if start.hour < 18:
        print("Outside the evening window; the scheduled guard starts at 18:12 JST.")
        return
    day = start.date().isoformat()
    due = start.replace(hour=20, minute=0, second=0, microsecond=0)
    end = due.replace(hour=23, minute=53)
    if start < due:
        print(f"Waiting for {due.isoformat()}", flush=True)
        time.sleep((due - start).total_seconds())

    next_generation = due + dt.timedelta(minutes=8)
    next_request = due
    while True:
        try:
            verify(day)
            print(f"{day}: verified one common live topic in five editions")
            return
        except Exception as exc:
            print(f"{now().isoformat()} verification failed: {exc}", flush=True)
        current = now()
        if current >= end:
            raise SystemExit(f"::error::{day}: could not verify all five editions before midnight")
        if current >= next_request and current < end - dt.timedelta(minutes=3):
            try:
                dispatch()
                print("Requested the existing reviewed publication workflow", flush=True)
            except (OSError, subprocess.SubprocessError) as exc:
                print(f"::warning::Dispatch failed: {exc}", flush=True)
            next_request = current + dt.timedelta(minutes=10)
        if current >= next_generation and current < end - dt.timedelta(minutes=18):
            try:
                subprocess.run(["gh", "workflow", "run", "prepare.yml", "--repo", REPO,
                                "--ref", "main"], check=True, timeout=45)
            except (OSError, subprocess.SubprocessError) as exc:
                print(f"::warning::Preparation request failed: {exc}", flush=True)
            next_generation = current + dt.timedelta(minutes=45)
        time.sleep(min(120, max(0, (end - now()).total_seconds())))


if __name__ == "__main__":
    run()
