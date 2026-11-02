#!/usr/bin/env python3
"""Search Openverse for legally usable sound-effect candidates."""

from __future__ import annotations

import argparse
import json
import sys
import urllib.parse
import urllib.request
from datetime import date


ENDPOINT = "https://api.openverse.org/v1/audio/"
BLOCKED_LICENSE_PREFIXES = ("by-nc",)
BLOCKED_LICENSES = {"nc-sampling+", "sampling+"}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Search Openverse audio for game-safe sound effects."
    )
    parser.add_argument("query", help="Search terms, e.g. 'knife swoosh'")
    parser.add_argument("--license", default="cc0", help="Comma-separated licenses")
    parser.add_argument("--limit", type=int, default=8, help="Number of results")
    parser.add_argument("--source", help="Restrict to an Openverse source")
    parser.add_argument("--exclude-source", help="Exclude an Openverse source")
    parser.add_argument(
        "--length",
        default="short,shortest",
        help="Comma-separated Openverse length filters",
    )
    parser.add_argument(
        "--category",
        default=None,
        help="Optional Openverse audio category filter, e.g. sound_effect",
    )
    parser.add_argument(
        "--sort",
        choices=["relevance", "indexed_on"],
        default="relevance",
        help="Openverse unstable__sort_by value",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Print JSON instead of a compact table",
    )
    return parser.parse_args()


def build_url(args: argparse.Namespace) -> str:
    params = {
        "q": args.query,
        "license": args.license,
        "length": args.length,
        "mature": "false",
        "page_size": str(args.limit),
        "unstable__sort_by": args.sort,
    }
    if args.category:
        params["category"] = args.category
    if args.sort != "relevance":
        params["unstable__sort_dir"] = "desc"
    if args.source:
        params["source"] = args.source
    if args.exclude_source:
        params["excluded_source"] = args.exclude_source
    return f"{ENDPOINT}?{urllib.parse.urlencode(params)}"


def fetch_json(url: str) -> dict:
    request = urllib.request.Request(url, headers={"User-Agent": "codex-openverse-sfx/1.0"})
    with urllib.request.urlopen(request, timeout=30) as response:
        return json.loads(response.read().decode("utf-8"))


def is_allowed_license(license_name: str | None) -> bool:
    if not license_name:
        return False
    license_name = license_name.lower()
    if license_name in BLOCKED_LICENSES:
        return False
    return not license_name.startswith(BLOCKED_LICENSE_PREFIXES)


def normalize_result(item: dict) -> dict:
    return {
        "title": item.get("title"),
        "creator": item.get("creator"),
        "source": item.get("source"),
        "license": item.get("license"),
        "license_url": item.get("license_url"),
        "duration_ms": item.get("duration"),
        "filetype": item.get("filetype"),
        "preview_url": item.get("url"),
        "foreign_landing_url": item.get("foreign_landing_url"),
        "attribution": item.get("attribution"),
        "download_date": date.today().isoformat(),
        "source_page_verified": False,
    }


def print_table(results: list[dict], url: str) -> None:
    print(f"Query URL: {url}")
    print("Verify each foreign_landing_url before shipping.\n")
    for index, result in enumerate(results, start=1):
        duration = result["duration_ms"]
        duration_text = f"{duration / 1000:.2f}s" if isinstance(duration, int) else "unknown"
        credit = "no attribution normally required" if result["license"] == "cc0" else "credit required"
        print(f"{index}. {result['title'] or '(untitled)'}")
        print(f"   creator: {result['creator'] or 'unknown'}")
        print(f"   license: {result['license']} ({credit})")
        print(f"   duration: {duration_text}, type: {result['filetype'] or 'unknown'}")
        print(f"   source: {result['source']}")
        print(f"   page: {result['foreign_landing_url']}")
        print(f"   preview: {result['preview_url']}")


def main() -> int:
    args = parse_args()
    url = build_url(args)
    try:
        payload = fetch_json(url)
    except Exception as exc:
        print(f"Openverse request failed: {exc}", file=sys.stderr)
        return 1

    raw_results = payload.get("results") or []
    results = [
        normalize_result(item)
        for item in raw_results
        if is_allowed_license(item.get("license")) and item.get("foreign_landing_url")
    ]

    if args.json:
        print(json.dumps({"query_url": url, "results": results}, indent=2))
    else:
        print_table(results, url)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
