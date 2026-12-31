# Reporting standard — how the status pages are written

The spec for [`STATUS.md`](../STATUS.md) and the pages in `docs/`. The trackers in this family share one principle:
**current state first, history elsewhere**. A reader must be able to see where the file stands in one screen, without
reading how it got there. [`STATUS.template.md`](../STATUS.template.md) is the blank copy.

This file is **adopted**, so it uses the **post-adoption profile**: the actors are those who fill in and apply the law, not
those who negotiated it.

## Writing rules

1. **Current state first.** The first sentence of every field, section and page says what is true now.
2. **One or two sentences per field.** Key fact in bold, then the date, then the links.
3. **Replace, do not append.** New information overwrites the old. No "update:", no chains of dates, no "previously".
4. **History has its own place.** The superseded state moves to [`TIMELINE.md`](../TIMELINE.md) or to `## History` at the bottom of the page.
5. **Remove expectations once they are met or missed.** "Expected in Q3" does not survive Q3.
6. **Event date, not detection date.** Use the date on the document. The day the tracker noticed it belongs in `docs/triage/`.
7. **Mark what is not confirmed:** "reported, not confirmed", with the source.
8. **No provenance stories.** How a document was found or downloaded belongs in the register or in `docs/triage/`.
9. **Say what is not decided.** "No date set" and "none adopted" are useful facts.
10. **Plain words, short sentences.** Explain an abbreviation on first use. One fact per bullet.
11. **Same claim, same words.** The status line in `README.md`, `STATUS.md` and `docs/summary.md` must agree.

## What goes where

| Place | Holds |
|---|---|
| [`STATUS.md`](../STATUS.md) | Now, in one screen |
| [`TIMELINE.md`](../TIMELINE.md) | Every dated event, with a source |
| [`docs/pipeline.md`](pipeline.md) | National laws per country, court cases, guidance and planned steps, one table per stage |
| [`docs/netherlands.md`](netherlands.md) | The Dutch act, the changed articles of the Civil Code, the choices made |
| [`docs/provisions/`](provisions/) | One page per subject |
| [`docs/what-changed.md`](what-changed.md) | The full comparison; `STATUS.md` holds the headline rows |
| [`extracts/adopted/`](../extracts/adopted/) | The text in force, per topic; quote from here |
| [`extracts/implementation/`](../extracts/implementation/) | The court cases |
| [`extracts/prior-law/`](../extracts/prior-law/) | Directive 85/374/EEC of 1985 |
| [`extracts/transposition-nl/`](../extracts/transposition-nl/) | The Dutch act and decree, and the Civil Code before and after, in Dutch |
| [`docs/fault-lines.md`](fault-lines.md) | What is contested, by whom, why it matters |
| [`docs/triage/`](triage/) | How a tracker finding was judged |

## `STATUS.md`: fixed section order

1. `# Status snapshot — …` with the **dashboard table** and the not-legal-advice note
2. `## One-line status`: at most three lines, ending with a link to `TIMELINE.md`
3. `## Where each institution stands`
4. `## Next milestones to watch`
5. `## What changed in the latest text vs earlier reporting`

**Dashboard.** Six rows: **Instruments** · **Status** · **Legal basis** · **Applies / transposes from** ·
**Latest live workstream** · **As of**.

**Institutions.** One block each for the **Commission** (database, late countries, evaluation), the **Member States** (national laws), the
**Court of Justice** (cases), **Parliament and Council** (no pending file) and the **Netherlands** (act and choices), always with
the same five fields:

- **Stage** — where this actor is now
- **Latest act** — its newest document or event, with links
- **Owner** — who is responsible
- **Position** — its stance in one line
- **Next** — its next expected step

Advisory bodies follow in a table: `Body | Latest act (date) | Position`.

**Milestones.** Forward-looking only, one line each, date in bold at the start. Remove a line once it has happened and add the event to
`TIMELINE.md`.

**What changed.** Two tables: **1985 → new directive** (`Provision | Current law | Adopted act`), and **new directive → adopted or proposed
change** (corrections, and what other acts change). "Current law" is Directive 85/374/EEC, which still applies to products placed on the market
before 9 December 2026. Never put an old rule in the column for the new text. Link the provision to its page and the text to its extract.

## Provision pages: fixed shape

`**Tracked because:**` one sentence → `## Where it stands` (a bullet per actor) → `## Current law` → `## Adopted text` → sections on
detail or the Netherlands → `## Status` → `## Open questions` → `## History`.

## Headings and columns that scripts read

Keep these exactly as they are. The deadline radar and the daily tracker look for them.

- `## Next milestones to watch`, with unchecked `- [ ]` items and full dates (`25 February 2027`).
  Never put a **past** date in an open milestone, not even as provenance: the script reads it as an overdue deadline
- the dashboard row `| **As of** | **DD Month YYYY** (= …) |`
- in [`docs/pipeline.md`](pipeline.md), `## Consultation status table` with the columns `Instrument`, `Closes` and `Status`; open rows say **Open**
- explicit anchors (`<a id="…">`), because other pages link to them

## Linking

- **Internal** link first: a `docs/` page or an `extracts/` anchor, otherwise the row in [`sources/README.md`](../sources/README.md).
  Relative paths only. Do not link to a page inside a PDF; GitHub cannot open it there.
- **External** link second: the authoritative URL from [`data/documents.yaml`](../data/documents.yaml). Do not invent URLs.
- CI checks links with lychee; hosts that block bots are listed in [`lychee.toml`](../lychee.toml).

## "As of"

**As of** is the date of `last_run` in [`data/tracker-state.yaml`](../data/tracker-state.yaml). The daily tracker keeps it in sync. It
says when the sources were last checked, **not** that the text was reviewed that day.

## Where each update lands

| New information | `STATUS.md` | Also update |
|---|---|---|
| A country is new in the EU database | Dashboard; status line; Member States **Stage** and **Latest act** | pipeline (country table and count), `fault-lines.md`, `README.md`, `docs/summary.md`, `TIMELINE.md` |
| An infringement step | Commission **Stage** | pipeline (infringement), `fault-lines.md`, `TIMELINE.md` |
| A judgment or a new question to the Court | Court **Stage** and **Latest act** | extract in `extracts/implementation/`, pipeline (court table), provision page, `sources/README.md`, `TIMELINE.md` |
| The database of judgments goes live, or guidance appears | Commission **Latest act**, **Next** | pipeline, provision page, `sources/README.md`, `TIMELINE.md` |
| The Commission opens a consultation | Commission **Latest act**; a milestone for the closing date | pipeline (open table), `TIMELINE.md` |
| A consultation closes | Commission **Stage**; remove the milestone | pipeline |
| Another act changes, or proposes to change, the directive | second what-changed table; Parliament and Council block | `what-changed.md`, extract, provision page, `TIMELINE.md` |
| A corrigendum to the directive | second what-changed table | `extracts/adopted/`, provision page, `TIMELINE.md` |
| A Dutch law, correction or parliamentary paper | Netherlands **Latest act**, **Next** | `netherlands.md`, extract, `sources/README.md`, `TIMELINE.md` |
| An opinion or position | Advisory table | `stakeholders.md` or `fault-lines.md` |

Any change to a count or a stage: check `README.md` and `docs/summary.md` too.
