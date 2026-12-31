# Product Liability Directive Tracker — File 2022/0302 (COD)

A personal, open tracker for the new EU **product liability directive**, adopted as
[Directive (EU) 2024/2853](http://data.europa.eu/eli/dir/2024/2853/oj). It decides who pays when a defective product harms a person: strict
liability of manufacturers and other companies in the chain, now also for software and AI.
The tracker follows how the directive is put into national law and applied, with extra attention for the **Netherlands** (Civil Code, Book 6).

> **Built from the [EU legislative-tracker template](https://github.com/frankdevlabs/eu-legislative-tracker-template).**
> The file this repo follows is set once in [`tracker.yaml`](tracker.yaml). The directive is adopted, so the pages follow the
> **post-adoption profile** in the [reporting standard](docs/reporting-standard.md): who applies the law, not who negotiated it.

> **Scope.** This repo tracks `2022/0302 (COD)` — Commission proposal **COM(2022) 495 final** of 2022-09-28, now Directive (EU) 2024/2853 —
> its national laws, court cases and corrections. The old Directive 85/374/EEC is followed as far as it still applies.
> It is **not** the European Product Act (`2026/0390`), the withdrawn AI liability directive (`2022/0303`), the Cyber Resilience Act
> (`2022/0272`) or the General Product Safety Regulation. The European Product Act and the Cyber Resilience Act have their own trackers.
> See [`tracker.yaml`](tracker.yaml) (`file_id` vs `keep_apart`).

**Current status (high level):** The new directive **applies since 9 December 2026** to products placed on the market or put into service from that date; older products stay under the directive of 1985. The **Netherlands transposed it on time**, in the Civil Code. The EU database lists laws of **10 of 27 Member States**; no infringement case was found. No change to the directive is pending. The Commission must evaluate it by **9 December 2030**. Snapshot: **[`STATUS.md`](STATUS.md)**.

---

## How this repo is organised

The repo deliberately separates three layers so that links stay stable over time:

| Layer | Folder | What it is | Mutable? |
|---|---|---|---|
| **Primary sources** | [`sources/`](sources/) | Register of every official document, with links to authoritative copies | append-only |
| **Operative-text extracts** | [`extracts/`](extracts/) | Plain text of the operative articles — [`adopted/`](extracts/adopted/) is the text in force, [`implementation/`](extracts/implementation/) the court cases, [`prior-law/`](extracts/prior-law/) the directive of 1985, [`transposition-nl/`](extracts/transposition-nl/) the Dutch act and the Civil Code before and after | versioned |
| **Analysis** | [`docs/`](docs/) | The human-readable analysis that links *to* the layers above | living |

### Navigation

- **[`STATUS.md`](STATUS.md)** — where the file stands right now (one screen).
- **[`TIMELINE.md`](TIMELINE.md)** — full chronology, every entry linked to a source.
- **[`docs/summary.md`](docs/summary.md)** — the plain-language summary.
- **[`docs/what-changed.md`](docs/what-changed.md)** — the directive of 1985 against the new one.
- **[`docs/pipeline.md`](docs/pipeline.md)** — national laws per country, court cases, guidance and planned steps.
- **[`docs/netherlands.md`](docs/netherlands.md)** — the Dutch act: what changed in the Civil Code, and the choices made.
- **[`docs/provisions/`](docs/provisions/)** — one page per subject, among them [products and software](docs/provisions/scope-products.md) and [who is liable](docs/provisions/liable-operators.md).
- **[`docs/fault-lines.md`](docs/fault-lines.md)** — what is contested now, by whom and why it matters.
- **[`docs/institutional-positions.md`](docs/institutional-positions.md)** — who applies the directive and what national choices exist.
- **[`docs/stakeholders.md`](docs/stakeholders.md)** — advisory bodies and stakeholders.
- **[`docs/instruments/related-instruments.md`](docs/instruments/related-instruments.md)** — related law and what is not tracked here.
- **[`docs/reporting-standard.md`](docs/reporting-standard.md)** — how the status pages are written.
- **[`sources/README.md`](sources/README.md)** — the document register.
- **Dutch memo** (private; needs access) — [Memo productaansprakelijkheid: stand van zaken 31 december 2026](https://claude.ai/artifact/HjwRvztQib6NZZb8hpoYeg)

---

## Linking conventions

1. **Relative links only.** Never link to `github.com/...` absolute URLs inside the repo — relative
   paths survive renames, forks and a move to a private mirror.
2. **Deep-link into extracts, not PDFs.** GitHub's PDF viewer does not support reliable
   `#page=` anchors, so to point at a specific article use the markdown extract's heading anchor,
   e.g. `extracts/adopted/DIR-2024-2853_damage-defect-operators-art5-8.md#article-7-2`.
3. **Source PDFs are committed in `sources/`.** The register also records the authoritative URL of each document. See
   [`NOTICE`](NOTICE) §2. The markdown extracts in [`extracts/`](extracts/) are the *linkable* working copies — link
   `extracts/...md#anchor`, not `sources/...pdf#page`.

## Naming convention for documents

`<INSTITUTIONAL-ID>_<short-description>_<ISO-date>.<ext>` — the stable document number first,
ISO date last, so chronological sort always works
(e.g. `DIR-2024-2853_product-liability-directive_2024-10-23`).

## Contributing / adding a document

Open an issue using [`.github/ISSUE_TEMPLATE/new-document.md`](.github/ISSUE_TEMPLATE/new-document.md),
or run the `register-document` skill: it adds the entry to [`data/documents.yaml`](data/documents.yaml),
regenerates the register row in [`sources/README.md`](sources/README.md). A corrigendum, judgment or Dutch act also gets a text
version; see the [guide](extracts/implementation/_TRANSCRIPTION_GUIDE.md).

---

## Reusing this template for another EU file

This repo was made from the [EU legislative-tracker template](https://github.com/frankdevlabs/eu-legislative-tracker-template).
To track a different file: *Use this template* → fill `tracker.yaml` → run `python3 bootstrap.py` →
follow the template's `SETUP.md`.

## Disclaimer & licence

This is a **personal project** published in a personal capacity. It is **not legal advice** and does
**not** represent the views of any employer. See **[`DISCLAIMER.md`](DISCLAIMER.md)**.

- Original analysis and commentary in this repo: licensed under **CC BY 4.0** — see [`LICENSE`](LICENSE).
- EU documents and third-party works are **not** covered by that licence — see [`NOTICE`](NOTICE).
