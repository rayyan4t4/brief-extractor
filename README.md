# Brief Extractor

An agent skill that turns a dense brief into a verified control sheet and a backwards plan — where every deadline, deliverable, and mark is grounded in a verbatim quote from the brief itself.

## The problem

Dense briefs hide what is actually owed. A semester-project brief, a client project brief, or a freelance spec buries the deadline on page three, splits the marks across a table, mixes format requirements into prose, and leaves group rules in a footnote. Students and freelancers skim, miss an item, and find out at submission. A brief can sit unread for two weeks precisely because reading it properly feels like work.

## How this is better

Web tools can summarise a brief, but a summary cannot be trusted: it can invent a date, round a mark, or promote a hint into a deliverable, and you cannot tell which lines it made up.

Brief Extractor works differently:

- **Quote-grounded extraction** — every extracted item (deadline, deliverable, format requirement, marks/weighting, group rule, constraint) is saved with the verbatim source line from the brief that proves it.
- **Verified by script** — `verify_quotes.py` normalises whitespace and case and checks that each quote actually exists in the brief text. Anything unverified is dropped or flagged, never delivered as fact.
- **Nothing invented** — ambiguous items go to *open questions*, never guessed. The brief's own words win over assumptions and conventions.
- **Backwards plan included** — `backwards_plan.py` counts back from the verified deadline to dated milestones: submit buffer, final check, complete draft, first half, setup/research, and start.

## Usage

1. Give the agent a brief in any format. It converts the brief to `brief.txt` without paraphrasing it.
2. The agent extracts into the fixed schema — deadline, deliverables, format requirements, marks/weighting, group rules, constraints, open questions — and saves `extracted.json` with a verbatim `quote` per item.
3. Verify the extraction:

   ```bash
   python3 scripts/verify_quotes.py brief.txt extracted.json
   ```

   This prints `VERIFIED` / `FAILED` per item, exits `1` if any quote fails, and writes `verified.json` containing only verified items plus a `flags` list.

4. Build the backwards plan:

   ```bash
   python3 scripts/backwards_plan.py --deadline "2026-12-01 23:59" --verified verified.json --out plan.md
   ```

   Or with a deliverable count instead: `--items 5`.

5. The agent delivers `control-sheet.md` (each item with its quote) and `plan.md` (dated milestones).

See `examples/brief.txt` and `examples/extracted.json` for a complete worked example.

## Keywords

assignment brief, project brief, deadline planner, requirements extraction, student tools, agent skill
