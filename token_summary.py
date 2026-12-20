#!/usr/bin/env python3
# SPDX-License-Identifier: 0BSD
"""Offline token usage summary for JSON Lines logs. Python 3.8+.

Run: python token_summary.py token-usage.jsonl
Each line should contain one usage record, directly or under "usage".
Recognized fields: cacheHit, cacheMiss, output. Missing counters count as zero.
Use one record per request, as cumulative snapshots would be counted repeatedly.
No prompts, responses or file contents are printed.
"""
import argparse
import json
import sys


def summarize(lines):
    totals = dict.fromkeys(("cacheHit", "cacheMiss", "output"), 0)
    accepted = skipped = 0
    for line in lines:
        if not line.strip():
            continue
        try:
            row = json.loads(line)
        except (ValueError, RecursionError):
            skipped += 1
            continue
        if isinstance(row, dict):
            row = row.get("usage", row)
        if not isinstance(row, dict) or totals.keys().isdisjoint(row):
            skipped += 1
            continue
        values = {key: row.get(key, 0) for key in totals}
        if any(type(n) is not int or n < 0 for n in values.values()):
            skipped += 1
            continue
        for key, count in values.items():
            totals[key] += count
        accepted += 1

    inputs = totals["cacheHit"] + totals["cacheMiss"]
    return dict(totals, records=accepted, skipped=skipped, inputTokens=inputs,
                totalTokens=inputs + totals["output"],
                cacheHitPercent=round(totals["cacheHit"] / inputs * 100, 2)
                if inputs else None)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("log", help="JSONL file path")
    args = parser.parse_args()
    try:
        with open(args.log, encoding="utf-8-sig") as source:
            result = summarize(source)
    except (OSError, UnicodeError) as error:
        parser.error(str(error))
    print(json.dumps(result, indent=2))
    return 0 if result["records"] else 1


if __name__ == "__main__":
    sys.exit(main())
