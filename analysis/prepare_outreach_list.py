#!/usr/bin/env python3
"""Clean an attendee export into a deduplicated outreach list.

Reference implementation of the list-preparation step: normalize LinkedIn profile URLs,
drop rows without a profile URL, and remove duplicates. It is not the original event-app
scraper, which is not included in this repository.

Usage:
  python3 analysis/prepare_outreach_list.py data/sample/attendee-export-sample.csv -o output/outreach-list.csv
"""
from __future__ import annotations

import argparse
import csv
import re
from pathlib import Path
from urllib.parse import urlparse


def normalize_linkedin(url: str) -> str:
    url = (url or "").strip()
    if not url:
        return ""
    if not re.match(r"^https?://", url, re.I):
        url = "https://" + url
    parsed = urlparse(url)
    host = parsed.netloc.lower()
    if not host.endswith("linkedin.com"):
        return ""
    path = parsed.path.rstrip("/").lower()
    match = re.match(r"^/(in|company)/([^/]+)", path)
    if not match:
        return ""
    return f"https://www.linkedin.com/{match.group(1)}/{match.group(2)}"


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("input")
    ap.add_argument("-o", "--out", required=True)
    args = ap.parse_args()

    with Path(args.input).open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))

    seen: set[str] = set()
    kept = []
    missing = duplicates = 0
    for row in rows:
        profile = normalize_linkedin(row.get("linkedin_url", ""))
        if not profile:
            missing += 1
            continue
        if profile in seen:
            duplicates += 1
            continue
        seen.add(profile)
        kept.append({
            "prospect_id": row.get("prospect_id", ""),
            "first_name": (row.get("first_name") or "").strip(),
            "last_name": (row.get("last_name") or "").strip(),
            "company": (row.get("company") or "").strip(),
            "linkedin_url": profile,
        })

    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["prospect_id", "first_name", "last_name", "company", "linkedin_url"])
        w.writeheader()
        w.writerows(kept)

    print(f"input rows          : {len(rows)}")
    print(f"dropped, no profile : {missing}")
    print(f"dropped, duplicate  : {duplicates}")
    print(f"outreach list       : {len(kept)} -> {out}")


if __name__ == "__main__":
    main()
