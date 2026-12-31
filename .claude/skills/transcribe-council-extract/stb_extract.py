#!/usr/bin/env python3
"""Turn the XML of a Dutch act, decree or regulation (Staatsblad, Staatscourant) into the Markdown used in
extracts/transposition-nl/. Reads the structure of the official file, so no text is retyped. Stdlib only.

  curl -sL https://zoek.officielebekendmakingen.nl/stb-2026-187.xml -o act.xml
  python3 -I stb_extract.py act.xml --list
  python3 -I stb_extract.py act.xml > body.md
  python3 -I stb_extract.py act.xml --check body.md   # every word of the source, in order

Covers the operative text and its annexes. Left out: preamble, signatures, explanatory note, footnotes.
"""
import argparse
import re
import sys
import xml.etree.ElementTree as ET

SKIP = {"noot", "nota-toelichting", "wetsluiting", "besluit-sluiting", "regeling-sluiting", "metadata", "colspec", "aanhef", "intitule"}
GROUPS = {"hoofdstuk", "paragraaf", "afdeling", "titeldeel", "subparagraaf"}
ROOTS = ("wettekst", "besluittekst", "regeling-tekst", "besluit-tekst")


def clean(s):
    return re.sub(r"\s+", " ", (s or "").replace("\xa0", " ")).strip()


def esc(s):
    return re.sub(r"([*_<\[\]])", r"\\\1", s)


def raw(e):
    out = [e.text or ""]
    for c in e:
        if c.tag not in SKIP:
            out.append(raw(c))
        out.append(c.tail or "")
    return "".join(out)


def text(e):
    return esc(clean(raw(e)))


def kop(e):
    k = e.find("kop")
    if k is None:
        return "", "", ""
    g = lambda n: clean(" ".join(raw(x) for x in k.findall(n)))
    return g("label"), g("nr").rstrip("."), g("titel")


def slug(nr):
    return re.sub(r"[^0-9a-z]+", "-", nr.lower()).strip("-")


class Out:
    def __init__(self):
        self.lines, self.seen = [], set()

    def add(self, s=""):
        self.lines.append(s)

    def anchor(self, a):
        base, n = a, 2
        while a in self.seen:
            a, n = f"{base}-{n}", n + 1
        self.seen.add(a)
        return f'<a id="{a}"></a>'


def quote(o, s):
    o.add("> " + s)
    o.add(">")


def block(e, o, depth, base):
    """Everything below an article: paragraphs, lists, definitions, tables, amendments."""
    pad = "&emsp;" * depth
    t = e.tag
    if t in SKIP or t == "kop":
        return
    if t == "al" or t in ("wat", "tussenkop", "aanhef.al"):
        s = text(e)
        if s:
            quote(o, pad + s)
    elif t in ("lid", "wijzig-lid"):
        nr = e.find("lidnr")
        lab = clean(raw(nr)) if nr is not None else ""
        kids = [c for c in e if c.tag != "lidnr"]
        a = o.anchor(f"{base}-{slug(lab)}") if base and lab and t == "lid" else ""
        first = True
        for c in kids:
            if first and c.tag == "al":
                quote(o, pad + a + (esc(lab) + " " if lab else "") + text(c))
            else:
                if first and lab:
                    quote(o, pad + a + esc(lab))
                block(c, o, depth, base)
            first = False
    elif t in ("li",):
        nr = e.find("li.nr")
        lab = clean(raw(nr)) if nr is not None else ""
        first = True
        for c in e:
            if c.tag == "li.nr":
                continue
            if first and c.tag == "al":
                quote(o, pad + (esc(lab) + " " if lab else "") + text(c))
            else:
                if first and lab:
                    quote(o, pad + esc(lab))
                block(c, o, depth, None)
            first = False
    elif t == "lijst":
        for c in e:
            block(c, o, depth + 1, None)
    elif t == "definitie-item":
        d = [c for c in e if c.tag == "definitie"]
        term = text(e.find("term"))
        nr = e.find("li.nr")                      # some acts letter their definitions
        lab = esc(clean(raw(nr))) if nr is not None else "–"
        first = True
        for x in d:
            for c in x:
                if first and c.tag == "al":
                    quote(o, f"{pad}{lab} *{term}* {text(c)}")
                else:
                    if first:
                        quote(o, f"{pad}{lab} *{term}*")
                    block(c, o, depth + 1, None)
                first = False
    elif t == "table":
        table(e, o)
    elif t == "artikel":
        article(e, o, nested=True)
    elif t in GROUPS and base is None:
        group(e, o, nested=True)
    else:
        if clean(e.text):
            quote(o, pad + esc(clean(e.text)))
        k = e.find("kop")
        if k is not None:
            quote(o, pad + "**" + esc(clean(" ".join(clean(raw(x)) for x in k))) + "**")
        for c in e:
            block(c, o, depth, base if t in ("artikeltekst", "al-groep", "wijzig-artikel") else None)


def table(e, o):
    for tg in e.iter("tgroup"):
        n = int(tg.get("cols", "2"))
        names = [c.get("colname") for c in tg.findall("colspec")]
        first = True
        o.add(">")
        for r in tg.iter("row"):
            cells = [""] * n
            pos = 0
            for x in r.findall("entry"):
                c = x.get("colname") or x.get("namest")
                if c in names:
                    pos = names.index(c)
                if pos < n:
                    cells[pos] = " <br> ".join(filter(None, (cell(y) for y in (x if len(x) else [x])))).replace("|", "\\|")
                pos += 1
            o.add("> | " + " | ".join(cells) + " |")
            if first:
                o.add("> |" + "---|" * n)
                first = False
        o.add(">")


def cell(y):
    if y.tag in SKIP:
        return ""
    if y.tag in ("lijst", "al-groep"):
        return " <br> ".join(filter(None, (cell(c) for c in y)))
    if y.tag == "li":
        return clean(" ".join(filter(None, (cell(c) for c in y))))
    return text(y)


def article(e, o, nested=False):
    lab, nr, tit = kop(e)
    base = f"artikel-{slug(nr)}" if nr and not nested else None
    if nested:
        quote(o, "**" + esc(clean(f"{lab} {nr} {tit}")) + "**")
    else:
        o.add(o.anchor(base or "artikel"))
        o.add()
        o.add(esc(f"## {lab or 'Artikel'} {nr}" + (f" — {tit}" if tit else "")))
        o.add()
    for c in e:
        block(c, o, 0, base)
    if not nested:
        while o.lines and o.lines[-1] in (">", ""):
            o.lines.pop()
        o.add()


def group(e, o, nested=False):
    lab, nr, tit = kop(e)
    s = esc(clean(f"{lab} {nr}") + (f" — {tit}" if tit else ""))
    if nested:
        quote(o, f"**{s}**")
    else:
        o.add(f"_{s}_")
        o.add()
    for c in e:
        if c.tag == "artikel" or c.tag == "wijzig-artikel":
            article(c, o, nested)
        elif c.tag in GROUPS:
            group(c, o, nested)
        elif c.tag != "kop":
            block(c, o, 0, None)


def annex(e, o):
    lab, nr, tit = kop(e)
    o.add(o.anchor(slug(clean(f"{lab} {nr}")) or "bijlage"))
    o.add()
    o.add(esc("## " + clean(f"{lab} {nr}") + (f" — {tit}" if tit else "")))
    o.add()
    for c in e:
        if c.tag != "kop":
            block(c, o, 0, None)
    while o.lines and o.lines[-1] in (">", ""):
        o.lines.pop()
    o.add()


def parts(root):
    body = next((x for r in ROOTS for x in root.iter(r)), None)
    if body is None:
        sys.exit("no operative text found")
    return body, [b for b in root.iter("bijlage") if not any(b in list(n.iter("bijlage")) for n in root.iter("nota-toelichting"))]


def words(s):
    return re.findall(r"\w+", s)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("file")
    p.add_argument("--list", action="store_true")
    p.add_argument("--check", metavar="MD")
    a = p.parse_args()
    body, annexes = parts(ET.parse(a.file).getroot())
    if a.list:
        for x in body.iter():
            if x.tag in ("artikel", "wijzig-artikel") or x.tag in GROUPS:
                print(("" if x.tag in GROUPS else "  ") + clean(" ".join(kop(x))))
        for b in annexes:
            print(clean(" ".join(kop(b))))
        return
    if a.check:
        def flat(e):
            if e.tag in SKIP:
                return ""
            return " ".join([e.text or ""] + [flat(c) + " " + (c.tail or "") for c in e])
        src = "".join(words(" ".join(flat(x) for x in [body] + annexes)))
        md = open(a.check, encoding="utf-8").read().split("\n---\n", 1)[-1]
        md = re.sub(r"<[^>]+>|&emsp;", " ", md)
        md = "".join(w.replace("_", "") for w in words(re.sub(r"\\([*_<\[\]|])", r"\1", md)))
        src = src.replace("_", "")
        if src == md:
            print(f"OK: {len(src)} characters identical, in order")
            return
        i = next((i for i, (x, y) in enumerate(zip(src, md)) if x != y), min(len(src), len(md)))
        print(f"DIFFERENT at {i}: source …{src[i-40:i+60]}… / result …{md[i-40:i+60]}…")
        sys.exit(1)
    o = Out()
    for c in body:
        if c.tag in ("artikel", "wijzig-artikel"):
            article(c, o)
        elif c.tag in GROUPS:
            group(c, o)
        elif c.tag != "kop":
            block(c, o, 0, None)
    for b in annexes:
        annex(b, o)
    print(re.sub(r"\n{3,}", "\n\n", "\n".join(o.lines)).strip())


if __name__ == "__main__":
    main()
