#!/usr/bin/env python3
"""Compute the campaign funnel from stage counts.

Usage:
  python3 analysis/funnel_metrics.py data/funnel.csv
"""
from __future__ import annotations

import argparse
import csv
from pathlib import Path


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("input", nargs="?", default=str(Path(__file__).resolve().parents[1] / "data" / "funnel.csv"))
    args = ap.parse_args()
    with Path(args.input).open(newline="", encoding="utf-8") as f:
        counts = {row["stage"]: int(row["count"]) for row in csv.DictReader(f)}

    sent = counts["connection_requests_sent"]
    accepted = counts["requests_accepted"]
    closed = counts["clients_closed"]
    print(f"founders at the event (organiser) : {counts['founders_at_event']:,}+")
    print(f"connection requests sent          : {sent}")
    print(f"requests accepted                 : {accepted}")
    print(f"acceptance rate                   : {accepted / sent:.1%}")
    print(f"clients closed                    : {closed}")
    print(f"accepted -> client                : {closed / accepted:.1%}")
    print(f"requests -> client                : {closed / sent:.1%}")


if __name__ == "__main__":
    main()
