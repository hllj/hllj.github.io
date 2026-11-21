#!/usr/bin/env python3
"""Export the Buttondown subscriber list as CSV (owner script, stdlib only).

Usage:
  BUTTONDOWN_API_KEY=... python3 scripts/export_subscribers.py [--out FILE] [--dry-run]
"""
import argparse
import csv
import json
import os
import sys
import urllib.error
import urllib.request

ENDPOINT = "https://api.buttondown.com/v1/subscribers"
COLUMNS = ["email", "creation_date", "type"]


def mask(key):
    return key[:2] + "***" if len(key) > 4 else "***"


def fetch_all(key):
    url = ENDPOINT
    while url:
        req = urllib.request.Request(
            url, headers={"Authorization": "Token " + key, "Accept": "application/json"}
        )
        with urllib.request.urlopen(req, timeout=30) as resp:
            data = json.load(resp)
        for item in data.get("results", []):
            yield item
        url = data.get("next")


def main():
    ap = argparse.ArgumentParser(description="Export Buttondown subscribers as CSV.")
    ap.add_argument("--out", metavar="FILE", help="write CSV to FILE instead of stdout")
    ap.add_argument("--dry-run", action="store_true",
                    help="print the request that would be made and exit (no network)")
    args = ap.parse_args()

    key = os.environ.get("BUTTONDOWN_API_KEY", "").strip()
    if not key:
        print("error: BUTTONDOWN_API_KEY environment variable is not set", file=sys.stderr)
        return 1

    if args.dry_run:
        print("GET " + ENDPOINT)
        print("Authorization: Token " + mask(key))
        print("(dry run: no request sent; pagination would follow the 'next' links)")
        return 0

    out = open(args.out, "w", newline="", encoding="utf-8") if args.out else sys.stdout
    try:
        w = csv.writer(out)
        w.writerow(COLUMNS)
        for s in fetch_all(key):
            w.writerow([
                s.get("email_address") or s.get("email", ""),
                s.get("creation_date", ""),
                s.get("type") or s.get("subscriber_type", ""),
            ])
    except urllib.error.HTTPError as e:
        print("error: Buttondown API returned HTTP %d" % e.code, file=sys.stderr)
        return 1
    except (urllib.error.URLError, OSError) as e:
        print("error: request failed: %s" % e, file=sys.stderr)
        return 1
    finally:
        if args.out:
            out.close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
