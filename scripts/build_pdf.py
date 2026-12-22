#!/usr/bin/env python3
"""Turn a speech in simple Markdown into a print-ready A4 PDF (English or Bangla).

Usage: python build_pdf.py final.md -o speech.pdf
Needs: pip install weasyprint, plus a Bangla font such as Noto Sans Bengali.
"""
import argparse
import html
import pathlib
import re

CSS = """
@page { size: A4; margin: 22mm 20mm;
        @bottom-center { content: counter(page) " / " counter(pages); font-size: 9pt; color: #666; } }
body { font-family: "Noto Serif", "Noto Serif Bengali", "Noto Sans Bengali", serif;
       font-size: 12pt; line-height: 1.6; color: #1a1a1a; }
h1 { font-size: 20pt; color: #0b3d6e; border-bottom: 2pt solid #0b3d6e; padding-bottom: 4pt; }
h2 { font-size: 13pt; color: #0b3d6e; margin-top: 18pt; break-after: avoid; }
.speech p { font-size: 15pt; line-height: 1.8; }
p, li { orphans: 3; widows: 3; overflow-wrap: anywhere; }
"""


def inline(text):
    text = html.escape(text)
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"\[([^\]]+)\]\((https?://[^\s)]+)\)", r'<a href="\2">\1</a>', text)
    return re.sub(r'(?<![">])(https?://[^\s<]+[^\s<.,;)])', r'<a href="\1">\1</a>', text)


def to_html(markdown):
    out, para, in_speech, open_list = [], [], False, None

    def flush():
        nonlocal open_list
        if para:
            out.append(f"<p>{inline(' '.join(para))}</p>")
            para.clear()
        if open_list:
            out.append(f"</{open_list}>")
            open_list = None

    for line in markdown.splitlines():
        line = line.strip()
        heading = re.match(r"(#{1,3}) (.+)", line)
        item = re.match(r"(?:([-*])|[0-9]+\.) (.+)", line)
        if heading:
            flush()
            level, title = len(heading[1]), heading[2]
            if in_speech and level <= 2:
                out.append("</div>")
                in_speech = False
            out.append(f"<h{level}>{inline(title)}</h{level}>")
            if level == 2 and title.lower() in ("speech", "বক্তৃতা"):
                out.append('<div class="speech">')
                in_speech = True
        elif item:
            tag = "ul" if item[1] else "ol"
            if open_list != tag:
                flush()
                out.append(f"<{tag}>")
                open_list = tag
            out.append(f"<li>{inline(item[2])}</li>")
        elif not line:
            flush()
        else:
            if open_list:
                flush()
            para.append(line)
    flush()
    if in_speech:
        out.append("</div>")
    return f'<!doctype html><meta charset="utf-8"><style>{CSS}</style>' + "\n".join(out)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source")
    parser.add_argument("-o", "--output", default="speech.pdf")
    args = parser.parse_args()
    from weasyprint import HTML
    HTML(string=to_html(pathlib.Path(args.source).read_text(encoding="utf-8"))).write_pdf(args.output)
    print(args.output)


if __name__ == "__main__":
    main()
