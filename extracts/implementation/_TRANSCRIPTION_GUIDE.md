# Transcription guide — court cases, corrections, Dutch law

Rules for the text versions in this folder, in [`../adopted/`](../adopted/) and in [`../transposition-nl/`](../transposition-nl/). The text must be
exact, so that a later version can be compared with it.

## Which documents

- **Transcribe** every corrigendum that changes the English or Dutch text, and any act that amends the directive.
- **Transcribe** the operative part of each judgment on product liability, and the questions of a pending case.
- **Transcribe** every Dutch act or decree that changes product liability, in Dutch, and the changed articles of the Civil Code.
- **Not transcribed:** laws of other Member States, guidance, reports, letters. They stay in the [register](../../sources/README.md) or in the
  table of [countries](../../docs/pipeline.md#states).

## Making a text version

**Official Journal and Court of Justice**

1. Get the XHTML from Cellar: `http://publications.europa.eu/resource/celex/<CELEX>` with the headers
   `Accept: application/xhtml+xml` and `Accept-Language: eng`. No WAF. In a corrigendum number, write the brackets as `%28` and `%29`.
   The PDF comes from the same address with `Accept: application/pdf;type=pdfa2a`; some documents only exist as `application/pdf`.
2. For an act, run the script from the root of the repo:

   ```bash
   python3 -I .claude/skills/transcribe-council-extract/oj_extract.py <file.html> --list
   python3 -I .claude/skills/transcribe-council-extract/oj_extract.py <file.html> --articles 1-7 --recitals --annexes > /tmp/out.md
   ```

**Staatsblad**

1. Get the XML: `https://zoek.officielebekendmakingen.nl/<id>.xml`, for example `stb-2026-422`. Get the PDF for `sources/member-states/`.
2. `python3 -I .claude/skills/transcribe-council-extract/stb_extract.py <file.xml> > /tmp/out.md`
3. `python3 -I .claude/skills/transcribe-council-extract/stb_extract.py <file.xml> --check <out.md>` must report OK.

**Civil Code**

Versions: `https://repository.officiele-overheidspublicaties.nl/bwb/BWBR0005289/manifest.xml` (Book 6) and `BWBR0005290` (Book 7).

**Always**

1. Add the header of the other files: title, source, status, hosted file, coverage, link to the analysis.
2. Compare the words of the source with the words of the result; nothing may be missing or extra.
3. Run `linkcheck.py`. It must end with "0 broken".

## Faithfulness

- Copy the text word for word, with the document's **own** numbering. **Keep errors in the source**, and name them in the header.
- Leave out only page headers, page numbers and footnotes; say so in the header.
- A correction of the directive goes into [`../adopted/DIR-2024-2853_corrigenda.md`](../adopted/DIR-2024-2853_corrigenda.md), not into the text.
