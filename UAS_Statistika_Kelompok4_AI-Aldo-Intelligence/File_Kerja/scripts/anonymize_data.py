"""Create anonymised public copies of the scraped Threads JSON files.

The analysis only uses post text, engagement counts, timestamp, topic, and a
media-presence flag.  Usernames, profile URLs, media CDN URLs, link previews, and
quoted-post payloads are therefore removed from the public release.

Usage::

    python scripts/anonymize_data.py
    python scripts/anonymize_data.py --input-dir archive/source_data --output-dir data/raw
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

DEFAULT_INPUT = Path("archive/source_data")
DEFAULT_OUTPUT = Path("data/raw")

FILES = {
    "doom_spending_raw.json": "doom_spending.json",
    "frugal living_raw.json": "frugal_living.json",
    "frugal_living_raw.json": "frugal_living.json",
}


def _anonymise_post(post: dict[str, Any]) -> dict[str, Any]:
    media = post.get("media") or []
    return {
        "id": post.get("id"),
        "timestamp": post.get("timestamp"),
        "text": post.get("text"),
        "likes": post.get("likes") or 0,
        "replies": post.get("replies") or 0,
        "reposts": post.get("reposts") or 0,
        "shares": post.get("shares") or 0,
        "media": [{"type": item.get("type")} for item in media if isinstance(item, dict)],
    }


def anonymise_file(path: Path) -> dict[str, Any]:
    with path.open("r", encoding="utf-8") as handle:
        payload = json.load(handle)
    posts = payload.get("posts", []) if isinstance(payload, dict) else payload
    return {
        "anonymized": True,
        "note": (
            "Public research release. Usernames, profile URLs, media URLs, link previews, "
            "and quoted posts were removed. Original scrape retained privately."
        ),
        "source": path.name,
        "scrapedAt": payload.get("scrapedAt") if isinstance(payload, dict) else None,
        "posts": [_anonymise_post(post) for post in posts],
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input-dir", type=Path, default=DEFAULT_INPUT)
    parser.add_argument("--output-dir", type=Path, default=DEFAULT_OUTPUT)
    args = parser.parse_args()

    args.output_dir.mkdir(parents=True, exist_ok=True)
    written = 0
    for source_name, target_name in FILES.items():
        source = args.input_dir / source_name
        if not source.exists():
            continue
        target = args.output_dir / target_name
        payload = anonymise_file(source)
        target.write_text(
            json.dumps(payload, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )
        print(f"[OK] {source} -> {target} ({len(payload['posts'])} posts)")
        written += 1

    if not written:
        raise SystemExit(
            f"No source files found in {args.input_dir}. Expected names such as "
            "'doom_spending_raw.json' and 'frugal_living_raw.json'."
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
