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
"""Translate Widoco's and LODE's own interface strings into Romanian, in the
generated index-ro.html and provenance-ro.html.

Widoco 1.4.25 ships UI-string bundles for en/es/fr/it/pt/de/nl/cs only, and LODE
ships label files for the same set: there is no widoco/ro.properties and no
lode/ro.xml, neither in the pinned 1.4.25 jar nor in dgarijo/Widoco master
(checked 2026-09-03, when 1.4.25 was still the latest release). `-lang ro`
therefore makes Widoco fall back to English for every section heading,
cross-reference label, legend entry, metadata label and backlink, while still
selecting the @ro labels and definitions from the translation overlay -- an
English frame around fully Romanian content. This script supplies the missing
bundle after the fact, from docs/i18n/chrome-ro.yaml.

Nothing here touches ontology/CAO_CRM-1.0.rdf: these are strings belonging to
the documentation tool, not to the model.

Why replacement is anchored to specific markup rather than done on the raw text:
the strings involved include `or`, `class`, `Date` and `Source`, which a blind
substitution would also hit inside term labels, IRIs and the Romanian prose
itself. Every rule below therefore matches a structural position that LODE and
Widoco emit predictably -- the <dt> of a <dl class="description">, a
<span class="backlink">, a heading's own text node, a title= attribute -- and
looks the English string up as a whole, never as a fragment of running text.
The two exceptions are marked PROSE: fixed sentences Widoco writes itself,
matched with their punctuation so they cannot collide with anything else.

Position in the pipeline (docs/build.sh): straight after postprocess_codes.py
and BEFORE postprocess_references.py. At that point the only English left in the
page is Widoco's and LODE's own chrome, which is exactly what this script
translates. Running it later would mean running it over the bibliography, whose
citations stay in English on purpose, and having to carve out regions -- the
fragile part of a job like this. Two scripts downstream depend on running after
it, and say so in their own comments: postprocess_acknowledgments.py anchors on
the (now Romanian) opening of Widoco's tool-credits paragraph, and
postprocess_i18n_marker.py writes a Romanian tooltip.

Usage: python3 postprocess_ro_chrome.py <html file> <index|provenance>
"""
import os
import sys

import yaml
from bs4 import BeautifulSoup, NavigableString

MARKER = "CAO_CRM: Romanian interface strings applied (docs/i18n/chrome-ro.yaml)"

STRINGS_YAML = os.path.join(os.path.dirname(os.path.abspath(__file__)), "i18n", "chrome-ro.yaml")


def load_strings():
    with open(STRINGS_YAML, encoding="utf-8") as f:
        data = yaml.safe_load(f)
    groups = {}
    for entry in data["strings"]:
        groups.setdefault(entry["use"], []).append(entry)
    return groups


def pairs(groups, *uses):
    """(en, ro) pairs for the given rules, longest English first.

    Length order matters: "classes, object properties and data properties" has
    to be substituted before "Classes", or the shorter match would corrupt the
    longer string it sits inside.
    """
    out = []
    for use in uses:
        for e in groups.get(use, []):
            if isinstance(e["en"], list):
                out.extend(zip(e["en"], e["ro"]))
            else:
                out.append((e["en"], e["ro"]))
    return sorted(out, key=lambda p: -len(p[0]))


def text_nodes(tag):
    return [n for n in tag.descendants if isinstance(n, NavigableString)]


def substitute(nodes, subs):
    """Substring substitution inside the given text nodes. Returns the count."""
    n = 0
    for node in nodes:
        s = original = str(node)
        for en, ro in subs:
            if en in s:
                s = s.replace(en, ro)
        if s != original:
            node.replace_with(NavigableString(s))
            n += 1
    return n


def substitute_whole(nodes, subs):
    """Replace a text node only when its stripped content IS the English string,
    preserving the surrounding whitespace. Used where the strings are short and
    generic ("or", "ToC") and a substring match would be reckless."""
    table = {en: ro for en, ro in subs}
    n = 0
    for node in nodes:
        s = str(node)
        ro = table.get(s.strip())
        if ro is None:
            continue
        lead = s[: len(s) - len(s.lstrip())]
        trail = s[len(s.rstrip()):]
        node.replace_with(NavigableString(lead + ro + trail))
        n += 1
    return n


def apply_index(soup, g):
    counts = {}

    # Labels of the cross-reference entries ("has super-classes", "is in domain
    # of"...) and of the metadata block at the top ("Authors:", "Issued on:").
    # Both are <dt>; the metadata ones can carry their value in the same node
    # ("Modified on: 2026-07-08"), hence substring rather than whole-node.
    dts = [n for dt in soup.find_all("dt") for n in text_nodes(dt)]
    counts["dt/meta"] = substitute(dts, pairs(g, "dt", "meta"))

    # Section headings. The composite ones read "<ontology name>: Overview" and
    # "Cross-reference for <ontology name> classes, object properties and data
    # properties", so the ontology's own name has to survive in the middle.
    heads = [n for h in soup.find_all(["h1", "h2", "h3", "h4"]) for n in text_nodes(h)]
    counts["heading"] = substitute(heads, pairs(g, "heading", "crossref", "meta"))

    # "back to ToC or Class ToC" and friends. Whole-node matching only: "or" and
    # "ToC" are far too short to substitute blindly, and inside a backlink span
    # each of them is its own text node anyway. The two backlinks that already
    # read "înapoi la cuprins" come from the hand-written intro-ro.html and
    # simply do not match, which is the intended outcome.
    backs = [n for span in soup.select("span.backlink") for n in text_nodes(span)]
    counts["backlink"] = substitute_whole(backs, pairs(g, "backlink"))

    # Tooltips of the c/op/dp/ap superscript markers, and of the same markers
    # repeated in the legend, where they carry the plural form.
    sup_table = {en: ro for en, ro in pairs(g, "suptitle")}
    n = 0
    for sup in soup.find_all("sup"):
        ro = sup_table.get((sup.get("title") or "").strip())
        if ro:
            sup["title"] = ro
            n += 1
    counts["suptitle"] = n

    # Legend body. The tooltips on its c/op/dp markers are already done by the
    # rule above; this is the visible text beside each one ("c: Classes"), which
    # sits in no heading and no <dt> of its own. Scoped to div.entity, not to the
    # whole legend: its <h2> has already been translated by the heading rule, and
    # "Legend" is a prefix of its own translation ("Legendă"), so a second pass
    # over that heading would substitute inside the result.
    legend = soup.select_one("#legend .entity")
    counts["legend"] = substitute(text_nodes(legend), pairs(g, "heading")) if legend else 0

    # PROSE: whole sentences Widoco writes itself. The acknowledgments credit is
    # split at the <a> tags it embeds, so each fragment is its own text node and
    # the links survive untouched.
    body = [n for n in text_nodes(soup) if n.parent.name not in ("script", "style")]
    counts["prose"] = substitute(body, pairs(g, "prose"))

    # The table of contents is assembled client-side by Widoco's own jQuery, so
    # its heading exists only as a string literal inside the inline <script>.
    n = 0
    for script in soup.find_all("script"):
        for node in text_nodes(script):
            counts_before = str(node)
            s = counts_before
            for en, ro in pairs(g, "script"):
                s = s.replace(en, ro)
            if s != counts_before:
                node.replace_with(NavigableString(s))
                n += 1
    counts["script"] = n

    # Safety net: anything still English in the one position where a missed
    # string would be most visible and most repetitive.
    english = {e["en"] for e in g["dt"]}
    left = sorted({dt.get_text().strip() for dl in soup.select("dl.description")
                   for dt in dl.find_all("dt")} & english)
    return counts, left


def apply_provenance(soup, g):
    # This page is chrome end to end -- it has no ontology content of its own
    # beyond names and URIs -- so the substitution can run over every text node.
    # `prov` is deliberately not applied to index-ro.html: "documentation" there
    # occurs inside Romanian prose as a repository path (`documentation/ro/`).
    nodes = [n for n in text_nodes(soup) if n.parent.name not in ("script", "style")]
    return {"prov": substitute(nodes, pairs(g, "prov", "prose"))}, []


def main():
    if len(sys.argv) != 3 or sys.argv[2] not in ("index", "provenance"):
        sys.exit("usage: postprocess_ro_chrome.py <html file> <index|provenance>")
    path, kind = sys.argv[1], sys.argv[2]

    with open(path, encoding="utf-8") as f:
        html = f.read()

    if MARKER in html:
        print(f"postprocess_ro_chrome.py: already applied to {path}, skipping")
        return

    groups = load_strings()
    soup = BeautifulSoup(html, "html.parser")
    counts, leftover = (apply_index if kind == "index" else apply_provenance)(soup, groups)

    total = sum(counts.values())
    if total == 0:
        sys.exit(f"postprocess_ro_chrome.py: nothing matched in {path} -- "
                 "Widoco's markup or its English strings changed, check chrome-ro.yaml")

    out = str(soup) + f"\n<!-- {MARKER} -->\n"
    with open(path, "w", encoding="utf-8") as f:
        f.write(out)

    detail = ", ".join(f"{k}={v}" for k, v in counts.items() if v)
    print(f"postprocess_ro_chrome.py: {total} replacement(s) in {path} ({detail})")
    if leftover:
        print("  WARNING: cross-reference labels still in English: " + ", ".join(leftover))


if __name__ == "__main__":
    main()
