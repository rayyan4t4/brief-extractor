#!/usr/bin/env python3
import argparse
import json
import re
import sys
from pathlib import Path


def normalize(text):
    return re.sub(r"\s+", " ", text.strip().lower())


def main():
    parser = argparse.ArgumentParser(description="Verify extracted quotes exist in the brief.")
    parser.add_argument("brief", help="Path to brief.txt")
    parser.add_argument("extracted", help="Path to extracted.json")
    parser.add_argument("--out", default=None, help="Path for verified.json (default: verified.json beside extracted.json)")
    args = parser.parse_args()

    brief_text = Path(args.brief).read_text(encoding="utf-8")
    items = json.loads(Path(args.extracted).read_text(encoding="utf-8"))
    if isinstance(items, dict):
        items = items.get("items", [])

    brief_norm = normalize(brief_text)
    verified = []
    flags = []

    for i, item in enumerate(items, 1):
        field = item.get("field", "")
        value = item.get("value", "")
        quote = item.get("quote", "")
        ok = bool(quote) and normalize(quote) in brief_norm
        status = "VERIFIED" if ok else "FAILED"
        print(f"{status}: [{field}] {value} -- quote: {quote!r}")
        if ok:
            verified.append(item)
        else:
            flags.append({"field": field, "value": value, "quote": quote, "reason": "quote not found in brief"})

    print(f"Summary: {len(verified)}/{len(items)} verified, {len(flags)} failed")

    out_path = Path(args.out) if args.out else Path(args.extracted).parent / "verified.json"
    out_path.write_text(json.dumps({"items": verified, "flags": flags}, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Wrote {out_path} with {len(verified)} verified items and {len(flags)} flags")

    sys.exit(1 if flags else 0)


if __name__ == "__main__":
    main()
