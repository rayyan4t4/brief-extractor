#!/usr/bin/env python3
import argparse
import json
from datetime import datetime, timedelta
from pathlib import Path


def parse_dt(value):
    for fmt in ("%Y-%m-%d %H:%M", "%Y-%m-%d %H:%M:%S", "%Y-%m-%d"):
        try:
            return datetime.strptime(value.strip(), fmt)
        except ValueError:
            continue
    raise SystemExit(f"Could not parse date/time: {value!r} (expected YYYY-MM-DD HH:MM)")


def fmt(dt):
    return dt.strftime("%Y-%m-%d %H:%M")


def main():
    parser = argparse.ArgumentParser(description="Build a backwards plan from a deadline.")
    parser.add_argument("--deadline", required=True, help='Deadline, e.g. "2026-12-01 23:59"')
    parser.add_argument("--items", type=int, default=None, help="Deliverable count")
    parser.add_argument("--verified", default=None, help="Path to verified.json")
    parser.add_argument("verified_pos", nargs="?", default=None, help="Path to verified.json (positional)")
    parser.add_argument("--today", default=None, help='Start date override, e.g. "2026-11-29" (default: today)')
    parser.add_argument("--out", default="plan.md", help="Output plan file")
    args = parser.parse_args()

    deadline = parse_dt(args.deadline)
    if args.today:
        start = parse_dt(args.today)
        if start.hour == 0 and start.minute == 0:
            start = start.replace(hour=9, minute=0)
    else:
        now = datetime.now()
        start = now.replace(hour=9, minute=0, second=0, microsecond=0)
        if now > start and start.date() == now.date():
            start = now.replace(second=0, microsecond=0)

    deliverables = []
    verified_path = args.verified or args.verified_pos
    if verified_path:
        data = json.loads(Path(verified_path).read_text(encoding="utf-8"))
        items = data.get("items", []) if isinstance(data, dict) else data
        deliverables = [it for it in items if it.get("field") == "deliverables"]
        item_count = args.items if args.items is not None else len(deliverables) or len(items)
    else:
        item_count = args.items if args.items is not None else 1

    remaining = deadline - start
    total_seconds = remaining.total_seconds()
    if total_seconds <= 0:
        raise SystemExit("Deadline is not after the start date; cannot build a backwards plan.")
    total_days = total_seconds / 86400
    compressed = total_days < 2

    alt_start = deadline - timedelta(seconds=total_seconds * 0.90)
    start_milestone = start if start <= alt_start else alt_start

    def pct(p):
        return deadline - timedelta(seconds=total_seconds * p)

    if compressed:
        final_check = deadline - timedelta(seconds=total_seconds * 0.15)
    else:
        final_check = deadline - timedelta(days=1)

    milestones = [
        (start_milestone, f"Start today: list the {item_count} deliverable(s), set up the workspace, and confirm the open questions."),
        (pct(0.85), "Setup and research: gather materials, tools, and references needed for every deliverable."),
        (pct(0.65), "First half complete: finish roughly half the deliverables in draft form."),
        (pct(0.40), "Complete draft: every deliverable exists in full draft form, ready to check."),
        (final_check, "Final check: verify format requirements, marks criteria, and file names against the brief."),
        (deadline - timedelta(hours=2), "Submit buffer: submit or be ready to submit now, two hours before the deadline."),
        (deadline, "Deadline: final submission time."),
    ]
    milestones.sort(key=lambda m: m[0])

    lines = []
    lines.append("# Backwards Plan")
    lines.append("")
    lines.append(f"Deadline: {fmt(deadline)}")
    lines.append(f"Start: {fmt(start_milestone)}")
    lines.append(f"Deliverables: {item_count}")
    lines.append(f"Time remaining: {total_days:.2f} days")
    if compressed:
        lines.append("")
        lines.append("Compressed schedule: less than 2 days remain, so milestones are compressed proportionally and the final check is hours, not a full day, before the deadline.")
    lines.append("")
    lines.append("## Milestones")
    lines.append("")
    for when, action in milestones:
        lines.append(f"- **{fmt(when)}** — {action}")
    if deliverables:
        lines.append("")
        lines.append("## Deliverables (verified)")
        lines.append("")
        for it in deliverables:
            lines.append(f"- {it.get('value', '')}")
    lines.append("")

    Path(args.out).write_text("\n".join(lines), encoding="utf-8")
    print("\n".join(lines))
    print(f"Wrote {args.out}")


if __name__ == "__main__":
    main()
