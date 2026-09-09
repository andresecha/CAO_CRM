#!/usr/bin/env python3
##
## CAO_CRM (Corpus Author Ontology CRM)
## Copyright (c) 2026 Andres Echavarria Pelaez
## Consortium Huma-Num ARIANE -- AMIS project (Advanced Metadata Intelligent System)
## Encoding carried out under the scientific direction and support of Fatiha Idmhand
##
## This file is part of the CAO_CRM publication package, licensed under the
## Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International
## License (CC BY-NC-SA 4.0). To view a copy of this license, visit
## https://creativecommons.org/licenses/by-nc-sa/4.0/
##
"""Build the Markdown review document for the Romanian interface strings, from
docs/i18n/chrome-ro.yaml.

Companion to build_review_doc.py, which does the same job for the 130 glossary
terms. It could not be reused: that one works term by term off the RDF inventory
and the translation overlays, while these are the documentation tool's own UI
strings, which exist in no ontology.

Same three-column presentation as the term review the reviewer has already seen:
Widoco's/LODE's English string, their own French rendering of the same interface
concept as an authoritative parallel, and our Romanian proposal to correct. Short
strings go in a table, whole sentences in quoted blocks -- a five-word table cell
is unreadable for a paragraph.

Corrections come back into chrome-ro.yaml (the `ro:` column, the only editable
one), and `make docs` then carries them into the generated pages.

Usage: python3 build_chrome_review_doc.py [output.md]
       default output: docs/i18n/review/review-chrome-ro.md
"""
import os
import sys

import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
YAML_PATH = os.path.join(ROOT, "docs", "i18n", "chrome-ro.yaml")
DEFAULT_OUT = os.path.join(ROOT, "docs", "i18n", "review", "review-chrome-ro.md")

# Rule name -> the section it belongs to in the review document, in reading order.
# Grouped by what the reviewer sees on the page, not by which tool emits it: the
# distinction between a Widoco string and a LODE string is ours, not theirs.
SECTIONS = [
    ("A. Section headings", ["heading", "crossref"]),
    ("B. Cross-reference labels (above each list of super-classes, domains, ranges...)", ["dt"]),
    ("C. Navigation links (\"back to ToC or Class ToC\")", ["backlink"]),
    ("D. Metadata labels, at the top of the page", ["meta"]),
    ("E. Tooltips of the c / op / dp / ap markers, and the legend", ["suptitle"]),
    ("F. Table of contents heading (built by the page's own script)", ["script"]),
    ("G. Provenance page (provenance-ro.html)", ["prov"]),
]

HEADER = """# CAO_CRM — Romanian interface strings, review

The Romanian documentation is generated with Widoco and LODE, and neither tool
ships a Romanian language pack: there is no `ro.properties` in Widoco 1.4.25 and
no `ro.xml` in LODE, nor in their current source repositories. Everything the
two tools write themselves — section headings, the labels above each list of
super-classes and domains, the navigation links, the metadata labels, the legend
— therefore came out in English, around Romanian content. The strings below are
the project's proposal to fill that gap. **None of them has been reviewed yet**:
they did not exist at the time of the review of the 130 glossary terms, the
introduction, the abstract, the description and the acknowledgments, which
Roxana Patras (Universitatea „Alexandru Ioan Cuza”, Iaşi) returned on
1 September 2026.

For each string: the **English** as the two tools write it, the **French** as
they themselves render it (an authoritative parallel for the same interface
concept — it is what the French edition of this documentation displays), and the
**Romanian** proposal to correct. Edit the Romanian column directly in this file;
the corrections will be carried back into the project's own files.

Nothing here belongs to the CIDOC-CRM / LRMoo / CRMdig model or to the CAO_CRM
ontology itself. These are interface strings only.

---
"""

FOOTER_TITLE = "H. Front-matter prose"

FOOTER_INTRO = """These three are ours, not Widoco's, but they were left out of the earlier review
for the same reason and come back with this one. The first is the one-sentence
subtitle printed under the title on the PDF cover page and shown beside the
Romanian entry on the site's home page; the second is the tooltip shown on the
small dagger (†) that marks every label and definition translated by the project
rather than taken from an official source.
"""


def esc(s):
    """Make a string safe inside a Markdown table cell."""
    return s.replace("|", "\\|").replace("\n", " ")


def table(entries):
    out = ["| English (Widoco / LODE) | Français (their own rendering) | Română — TO REVIEW |",
           "| --- | --- | --- |"]
    for e in entries:
        out.append(f"| {esc(e['en'])} | {esc(e.get('fr') or '—')} | **{esc(e['ro'])}** |")
    return "\n".join(out)


def prose_block(e):
    joined = lambda v: " ".join(v) if isinstance(v, list) else v
    return (f"**English (source)**\n> {joined(e['en'])}\n\n"
            f"**Français (their own rendering)**\n> {joined(e.get('fr') or '—')}\n\n"
            f"**Română — PLEASE REVIEW / CORRECT BELOW**\n> {joined(e['ro'])}\n")


def main():
    out_path = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_OUT
    with open(YAML_PATH, encoding="utf-8") as f:
        data = yaml.safe_load(f)

    by_use = {}
    for e in data["strings"]:
        by_use.setdefault(e["use"], []).append(e)

    parts = [HEADER]
    for title, uses in SECTIONS:
        entries = [e for u in uses for e in by_use.get(u, [])]
        if not entries:
            continue
        parts.append(f"\n## {title}\n\n{table(entries)}\n\n---\n")

    prose = by_use.get("prose", [])
    if prose:
        parts.append("\n## I. Whole sentences written by Widoco itself\n\n"
                     "Longer than a table cell, so quoted in full. Wording may be "
                     "reordered freely as long as the meaning holds.\n")
        for e in prose:
            parts.append(f"\n**`{e['key']}`**\n\n{prose_block(e)}\n---\n")

    parts.append(f"\n## {FOOTER_TITLE}\n\n{FOOTER_INTRO}")
    for e in data.get("front_matter", []):
        parts.append(f"\n**`{e['key']}`**\n\n{prose_block(e)}\n---\n")

    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write("".join(parts))

    n = len(data["strings"]) + len(data.get("front_matter", []))
    print(f"build_chrome_review_doc.py: {n} strings -> {out_path}")


if __name__ == "__main__":
    main()
