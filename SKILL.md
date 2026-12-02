# Brief Extractor

## Read the brief into plain text first

- Accept the brief in any format the user hands over — PDF, DOCX, image, pasted text, a Classroom post, or a web page — and convert it to a single plain-text file, `brief.txt`, before extracting anything.
- Keep the brief's original line breaks and wording in `brief.txt`; do not paraphrase, summarise, or clean up its language at this stage.
- If part of the brief is unreadable, scanned badly, or missing, say so plainly and list what could not be read instead of guessing at it.
- Record where the brief came from and when it was read at the top of the working folder notes.

## Extract into the fixed schema, with a verbatim quote per item

- Extract only into these fields: `deadline`, `deliverables`, `format_requirements`, `marks`, `group_rules`, `constraints`, and `open_questions`.
- Save every extracted item to `extracted.json` as an object with `field`, `value`, and `quote`, where `quote` is the verbatim source line from `brief.txt` that proves the item.
- Copy each quote character for character from the brief, including its numbers, dates, and units; never reconstruct a quote from memory or from the extracted value.
- Split combined lines into separate items when one line carries two obligations, and give each item the same quote or its own exact sub-line.
- Leave a field empty when the brief does not mention it; an empty field is a finding, not a gap to fill.

## Never invent, and put ambiguity in open questions

- Never invent a date, a deadline time, a mark, a weighting, a word count, a file format, or a group size that the brief does not state.
- Put every ambiguous, contradictory, or implied item under `open_questions` with its quote, and never promote it to a confirmed field by guessing.
- Let the brief's own words win over assumptions, course conventions, past briefs, and what similar assignments usually require.
- Treat times without a timezone, dates without a year, and marks without a total as ambiguous until the brief or the user resolves them.
- Do not infer a deliverable from a verb, a hint, or a marking criterion alone; a deliverable needs a line that actually requires it.

## Verify every quote with the script before delivering anything

- Run `python3 scripts/verify_quotes.py brief.txt extracted.json` after extraction and read its per-item output, not just its exit code.
- Drop or flag every item whose quote returns FAILED; never deliver a failed item as if it were confirmed.
- Re-check a failed item once against `brief.txt` in case of a copying slip, fix the quote only to the brief's exact wording, and re-run the script.
- Deliver only the items in the resulting `verified.json`, and carry its `flags` list into the control sheet so the user sees what was removed and why.
- Stop and report the failure plainly if most items fail verification, because that means the extraction or the brief text is wrong, not that the script is too strict.

## Build the backwards plan from the verified deadline

- Run `python3 scripts/backwards_plan.py --deadline "YYYY-MM-DD HH:MM" --verified verified.json --out plan.md` using only a verified deadline.
- Refuse to build a dated plan from an unverified or open-question deadline; offer an undated checklist instead and say why.
- Check the plan's milestones are in chronological order and that the submit buffer sits before the deadline, not after it.
- Surface the plan's compression note when less than two days remain, so the user knows the schedule is squeezed rather than normal.
- Scale the work blocks to the verified deliverable count; do not add deliverables to the plan that are not in `verified.json`.

## Deliver the control sheet and the plan

- Deliver `control-sheet.md` with one section per schema field, each item followed by its verbatim quote in quotation marks.
- Deliver `plan.md` from the backwards planner alongside the control sheet, with real calendar dates on every milestone.
- Put `open_questions` at the end of the control sheet as explicit questions for the setter or the user, each with the quote that raised it.
- State plainly in the delivery what was dropped or flagged by verification, and what remains unresolved.
- Keep `brief.txt`, `extracted.json`, and `verified.json` with the deliverables so any item can be re-checked against its source line later.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.
- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Ask the user for the original brief file when only a screenshot, a forwarded summary, or someone else's notes are available.
- Re-run the whole extraction from a fresh `brief.txt` when the brief is updated or replaced, rather than patching the old extraction.
- Hand the user the open questions to take to the instructor or client when the brief itself cannot settle them.
