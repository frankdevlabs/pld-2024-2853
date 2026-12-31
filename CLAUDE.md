# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

> **Built from the [EU legislative-tracker template](https://github.com/frankdevlabs/eu-legislative-tracker-template).**
> The file this repo follows is defined once in [`tracker.yaml`](tracker.yaml); identity values in the
> static docs are filled from it by `python3 bootstrap.py`. **Do not run it again**: it takes no
> options and overwrites `STATUS.md` with the empty template.

## What this repo is

A personal, open **legislative tracker** — not a software project. It follows one EU file:
**2022/0302 (COD)**, the *product liability directive*, adopted as **Directive (EU) 2024/2853** (OJ 18 November 2024, in force
8 December 2024, for products placed on the market from 9 December 2026; proposal COM(2022) 495 final), its national laws and court cases.
Subject: compensation for damage by defective products, including software. (These facts come from [`tracker.yaml`](tracker.yaml).)

**Profile:** post-adoption. The status pages describe who applies the law, not who negotiated it. Implementation is in
[`docs/pipeline.md`](docs/pipeline.md) (national laws per country, court cases, guidance, planned steps) and
[`docs/netherlands.md`](docs/netherlands.md); the writing rules are in [`docs/reporting-standard.md`](docs/reporting-standard.md).

**Scope guard:** this repo tracks `2022/0302 (COD)` **only**. The authoritative scope is
[`tracker.yaml`](tracker.yaml) (`file_id` vs `keep_apart`). Keep these apart:

- `2026/0390 (COD)`, European Product Act: product safety and market access, not compensation. Own tracker.
- `2022/0303 (COD)`, AI liability directive: proposed on the same day, fault-based, **withdrawn** in 2025. Not followed.
- `2022/0272 (COD)`, Cyber Resilience Act: security rules for digital products. Own tracker.
- `2026/0356 (COD)`, Digital Fairness Act, and `2020/0361 (COD)`, Digital Services Act: own trackers.
- Regulation (EU) 2023/988 on general product safety: not here.
- Directive 85/374/EEC (1985) is the predecessor. It **still applies** to products placed on the market before 9 December 2026: say which
  of the two a rule or judgment is about. All court cases up to now concern the old one.
- The Dutch act was bill **36906**. The rules are in the Civil Code (BW), not in the act itself.

There is no build, no app, no test suite. The "code" is Markdown + YAML + three Python skill drivers.

## Three-layer architecture (the big picture)

The repo deliberately separates three layers so links stay stable as the file evolves:

| Layer | Folder | What it is | Mutability |
|---|---|---|---|
| **Primary sources** | `sources/` | Register of every official document; PDFs/DOCX committed (incl. LIMITE — see `NOTICE` §2) | append-only |
| **Operative-text extracts** | `extracts/` | Diffable plain-text transcriptions of the operative articles, one set per version | versioned |
| **Analysis** | `docs/` | Human-readable analysis linking *down* into the two layers above | living |

`extracts/adopted/` holds the **text in force** (`DIR-2024-2853`, from the Official Journal) and its corrections: quote from here.
Rules: [`CLAUDE.md`](extracts/adopted/CLAUDE.md). The slices are listed in [`tracker.yaml`](tracker.yaml) (`extract_slices`).
`extracts/implementation/` holds the **court cases**. Rules: [`_TRANSCRIPTION_GUIDE.md`](extracts/implementation/_TRANSCRIPTION_GUIDE.md).
`extracts/prior-law/` holds the full text of **Directive 85/374/EEC**.
`extracts/transposition-nl/` holds the **Dutch act and decree** and the articles of the **Civil Code** before and after, in Dutch.

## Single sources of truth (don't hand-edit downstream copies)

- **`data/documents.yaml`** is the canonical document register. `sources/README.md` is its *rendered*
  table — edit the YAML, then update the table to match. Never edit the table alone.
- **`data/tracker-state.yaml`** is **auto-maintained by the daily tracker routine** (a scheduled remote
  agent that hashes watched source pages T1-*/T2-*/T3-*). The header says "Do not edit by hand" — respect it.
- **`data/positions.csv`** backs the institutional/provision comparison; keep it in sync with the
  `docs/provisions/*` and `docs/institutional-positions.md` prose.
- **`STATUS.md`** is the one-screen current snapshot (format spec: `docs/reporting-standard.md`);
  **`TIMELINE.md`** is the full sourced chronology. `STATUS.md`'s "What changed" table (headline subset) and
  its full counterpart **`docs/what-changed.md`** (every tracked provision, deep-linked to the operative
  extracts) are the authority on what the directive changed compared with 1985 — consult them before
  you assert a rule.

## Adding a corrigendum, judgment or Dutch text (the live workflow)

- **Corrigendum or amending act:** follow [`extracts/implementation/_TRANSCRIPTION_GUIDE.md`](extracts/implementation/_TRANSCRIPTION_GUIDE.md): register
  the document, take the text from the Official Journal XHTML with `oj_extract.py`, compare it word for word, and link it from
  [`docs/pipeline.md`](docs/pipeline.md) and the provision page.
- **Judgment or question to the Court:** copy the operative part or the questions from the XHTML in the EU law database into
  [`CJEU_cases-on-directive-85-374.md`](extracts/implementation/CJEU_cases-on-directive-85-374.md). A case on the new directive gets its own file.
- **Dutch act or decree:** download the XML from `https://zoek.officielebekendmakingen.nl/<id>.xml` (for example `stb-2026-422`)
  and run `stb_extract.py`, then `stb_extract.py --check`. It must report that the words are identical and in the same order.
- **A new country in the EU database:** change the count in `README.md`, `STATUS.md`, `docs/summary.md`, `docs/pipeline.md` and
  `docs/fault-lines.md` in the same pull request. The texts themselves are not transcribed.
- **Guidance, reports, letters:** register only; no text version.

## Adding a Council or Parliament text

There is no pending file. If the Commission proposes to amend the directive, use the skills `transcribe-council-extract` and
`transcribe-parliament-extract`; they contain the rules for tracked changes and for documents behind the AWS-WAF
(`python3 $HOME/law-tracker/lib/fetch_blocked_doc.py "<url>" "<output_path>"`).

Internal link and anchor check, run it before every commit; it must end with "0 broken":

```bash
python3 .claude/skills/transcribe-council-extract/linkcheck.py .
```

## Conventions

- **Relative links only** inside the repo — never `github.com/...` absolute URLs (they break on rename/fork/mirror).
- **Deep-link into `extracts/*.md#anchor`, not `sources/*.pdf#page`** — GitHub's PDF viewer can't anchor to a page.
- **Document naming:** `<INSTITUTIONAL-ID>_<short-description>_<ISO-date>.<ext>` — stable number first, ISO
  date last, so chronological sort works (e.g. `DIR-2024-2853_product-liability-directive_2024-10-23.pdf`).
- **Link checking (CI):** `lychee` runs on push/PR/weekly via `.github/workflows/link-check.yml`, configured
  by `lychee.toml`. Internal links are checked strictly; some external hosts (consilium register, EUR-Lex,
  Oeil, LinkedIn) are excluded because they bot-block or 404 for unreleased LIMITE docs.

## Disclaimer

Personal project, **not legal advice**, not any employer's view (`DISCLAIMER.md`). Original commentary is
CC BY 4.0 (`LICENSE`); EU documents and third-party works are not (`NOTICE`). Extracts are working
transcriptions — verify against the authoritative source before relying on them.
