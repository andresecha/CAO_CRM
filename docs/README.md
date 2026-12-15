<!--
CAO_CRM (Corpus Author Ontology CRM)
Copyright (c) 2026 Andres Echavarria Pelaez
Consortium Huma-Num ARIANE -- AMIS project (Advanced Metadata Intelligent System)
Encoding carried out under the scientific direction and support of Fatiha Idmhand

This file is part of the CAO_CRM publication package, licensed under the
Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International
License (CC BY-NC-SA 4.0). To view a copy of this license, visit
https://creativecommons.org/licenses/by-nc-sa/4.0/
-->
# docs/ — generated human-readable documentation

**Tool:** [Widoco](https://github.com/dgarijo/Widoco) (jar-based, generates a full static HTML documentation site including sections, cross-references, and a changelog from `owl:versionIRI` history). Alternative: [pyLODE](https://github.com/RDFLib/pyLODE) (Python, lighter output) if Java/Widoco is undesirable.

**Run** (from the repo root — equivalently, `make docs`):
```bash
bash docs/build.sh ontology/CAO_CRM-1.0.rdf
```
(If invoking `build.sh` directly from inside `docs/` instead, drop the `docs/` prefix from both the script and the ontology path: `bash build.sh ontology/CAO_CRM-1.0.rdf` — `build.sh` resolves the ontology path relative to the repo root it computes from its own location, not from the caller's cwd.)

**Pass criteria:** `site/index-{en,fr,es,ro,pt}.html` all build without error and include non-empty, real (not just placeholder-template) content for classes, object properties, and datatype properties.

**Output:** `site/` — **not** gitignored (see `.gitignore`): it's committed as a ready-to-view artifact, so regenerate with the command above and commit the result whenever `ontology/CAO_CRM-1.0.rdf` changes. Five HTML entry points: `index.html` (a small hand-generated landing page linking the four languages — needed because this is what GitLab/GitHub Pages serves at the site root, and Widoco itself never produces a bare `index.html`) plus `index-{en,fr,es,ro}.html`, one per language, each a fully self-contained file — `build.sh` deliberately does NOT use Widoco's combined `-lang` multi-language call (see "Multi-language build" below for why).

**PDF export:** `build.sh` also exports each of the four finished HTML files to PDF (`CAO_CRM-<version>-{en,fr,es,ro}.pdf`, e.g. `CAO_CRM-1.0-fr.pdf`), linked from `index.html`. Two-step pipeline: a headless Chrome/Chromium binary found on `PATH` (tried in order: `google-chrome`, `google-chrome-stable`, `chromium`, `chromium-browser`) renders the page with `--dump-dom` — needed because Widoco's own page converts its `<span class="markdown">` blocks to real HTML client-side, via JavaScript — and WeasyPrint then compiles that already-rendered HTML into the PDF, for its proper CSS `@page` support (page numbers, margins, the print-only cover page). The step is skipped (with a printed note, not a build failure) if either tool is missing — the HTML remains the primary, always-produced output. Since the PDF is exported from the exact same post-processed HTML Widoco/`postprocess_codes.py` produced, the two never drift out of sync with each other; regenerate both together with the single `build.sh` command above.

**Published via GitHub Pages:** see `.github/workflows/pages.yml` at the repo root — it copies `docs/site/` verbatim into `public/` on every push to the default branch; it does not rebuild via Widoco in CI (no JDK needed there), so the committed `docs/site/` must already be current. (The GitLab CI/CD equivalent, `.gitlab-ci.yml`, applies to the institutional GitLab copy — see README.md section 5.)

## Pending review: Italian

Romanian and Portuguese are reviewed and published; only Italian is still waiting, on Simone
Rebora's review of `docs/i18n/review/review-it.md`. Its draft files are gitignored (see the
Italian block of `.gitignore`). When the corrected document comes back:

1. Check that it actually differs from the copy that was sent, then save it over
   `docs/i18n/review/review-it.md` and remove that line from `.gitignore`.
2. Carry its four sections into their sources, changing only the Italian (the table is in
   `docs/i18n/README.md`, "Where a review lands"): A into `PARAGRAPHS["it"]` of
   `docs/postprocess_acknowledgments.py`, B into `docs/intro-it.html`, C into
   `docs/config-it.properties`, D (the 130 terms) into `docs/i18n/translations-it/*.yaml`. Then,
   from `docs/i18n/`, run `python3 scripts/compile_i18n_overlay.py translations-it
   CAO_CRM-1.0-i18n-it.ttl it` and `python3 scripts/check_consistency.py translations-it
   glossary_crosswalk-it.yaml term_inventory.json`; regenerating the review document with
   `build_review_doc.py it` must reproduce what the reviewer returned.
3. Wire `it` into `docs/build.sh` and into the per-language dictionaries of the post-processing
   scripts, following what was done for `pt`, and take the Italian files out of `.gitignore`.
4. Run `make docs` and `make validate`; check that the other four languages come back unchanged and
   that the Italian page and PDF read correctly.
5. Credit the reviewer, update this README and `docs/i18n/README.md`, and deposit the Italian layer
   and documentation on Nakala.

## Build design notes

- **Self-contained output (`-uniteSections`, `-includeAnnotationProperties`):** each language builds to a single, fully self-contained HTML file, viewable directly via `file://`. Without `-uniteSections`, Widoco splits content across separate `sections/*.html` files stitched together client-side via jQuery AJAX — which silently fails to load on local files (same-origin restrictions), leaving the documentation apparently empty when opened directly.

- **Abstract vs. Introduction:** the Abstract section is populated automatically from `dcterms:abstract` on the ontology header. The Introduction has no RDF-annotation equivalent Widoco reads, so it's supplied per language via Widoco's `pathToIntro` config option (`config-{lang}.properties` + `intro-{lang}.html`).

- **Widoco constraints handled by `build.sh`:** `-confFile` and `-getOntologyMetadata` are mutually exclusive (Widoco's own stated restriction) — using `pathToIntro` therefore means metadata (abstract, license, authors...) is not auto-extracted from the RDF at build time and must live in each config file. And `pathToIntro` only accepts an **absolute** path (it is not resolved relative to the working directory or to the config file's folder) — `build.sh` substitutes an absolute path into a throwaway temp copy of each `config-{lang}.properties` at build time, so the committed config files stay portable (relative paths, no machine-specific paths committed).

- **Nothing machine-specific, nothing platform-specific, in the committed output:** `docs/site/` is
committed, published and deposited on Nakala as a citable artifact, so a path that only resolves on
the build machine is a defect, not a detail. Two are handled: the print cover's ARIANE logo is
embedded as a `data:` URI rather than linked (a relative path breaks the PDF, since WeasyPrint reads
a copy of the page from a temp directory, and an absolute one bakes in the builder's own filesystem
path — see `postprocess_titlepage.py`), and Widoco's `..\index-<lang>.html` back-link on every
provenance page, written with a Windows separator, is normalized to `../` right after the Widoco
passes.

- **Division of responsibility:** `-confFile` supplies only content Widoco cannot source from the RDF (the Introduction, the per-language abstract/description/status) — never to override anything the RDF header already states. If a header value is wrong, fix it in `ontology/CAO_CRM-1.0.rdf` itself: every other consumer of the header (catalogs, FAIR harvesters) reads the same triples.

## Multi-language build: en/fr/es/ro/pt, five separate files, five custom introductions

`build.sh` runs Widoco **five times**, not once with a combined `-lang` call. The language list lives in a single `LANGS` variable at the top of the Widoco section; every post-processing step downstream iterates over it, so a language is wired in exactly once.

1. `-lang en` with `-confFile`/`pathToIntro=intro-en.html` (config: `config-en.properties`).
2. `-lang fr` with `-confFile`/`pathToIntro=intro.html` (config: `config-fr.properties`) — the French intro keeps the bare filename `intro.html`.
3. `-lang es` with `-confFile`/`pathToIntro=intro-es.html` (config: `config-es.properties`).
4. `-lang ro` with `-confFile`/`pathToIntro=intro-ro.html` (config: `config-ro.properties`) — see "Romanian" below.
5. `-lang pt` with `-confFile`/`pathToIntro=intro-pt.html` (config: `config-pt.properties`) — see "Portuguese" below.

Each language has its own hand-written, hand-translated Introduction and its own translated `abstract`/`description`/`status` fields, all reflecting the model's published 1.0 state (41 classes, 84 object properties, 5 data properties). The four outputs are fully independent: each language's Introduction text appears only in its own file.

**If the ontology header or any of these facts change**, all five `intro-*.html` and `config-*.properties` files need re-syncing by hand — there is no automated single source of truth for this prose, only the RDF's own header (which the `abstract`/`description` fields paraphrase, in each language) and `decisions/fr/*.md` (which the Design Rationale / Consistency sections summarize).

### Romanian: a language pack neither tool ships

Widoco 1.4.25 ships UI-string bundles for **en, es, fr, it, pt, de, nl, cs only** — there is no `ro.properties` in the jar, nor in `dgarijo/Widoco` master, and LODE has no `ro.xml` either. `-lang ro` therefore makes Widoco log `Language file not found for ro!! Loading english by default` and render its own section headings, cross-reference labels, navigation links, metadata labels and legend in English, while still selecting the `@ro` labels and definitions from the overlay — an English frame around fully Romanian content.

`postprocess_ro_chrome.py` supplies the missing bundle after the fact, from `i18n/chrome-ro.yaml` (71 interface strings plus the front-matter prose, each with Widoco's/LODE's own English and French rendering alongside the Romanian). It runs on `site/index-ro.html` and `site/provenance/provenance-ro.html`, **straight after `postprocess_codes.py` and before `postprocess_references.py`** — at that point the only English left in the page is the chrome being replaced, so no region has to be carved out around the bibliography, whose citations stay in English on purpose.

Because the strings involved include `or`, `class`, `Date` and `Source`, nothing is substituted on raw text: every rule matches a structural position the two tools emit predictably (the `<dt>` of a `<dl class="description">`, a `<span class="backlink">`, a heading's own text node, a `title=` attribute) and looks the English string up whole. The two exceptions are the fixed sentences Widoco writes itself, matched with their punctuation.

Three consequences the build depends on, all verified against a real `-lang ro` run rather than assumed:

- The output file is still named `index-ro.html`, so the Romanian pass can share the `site/` output folder with the other three without clobbering `index-en.html`.
- LODE emits one recoverable `ro.xml not found` XSLT warning, absorbed by the same English fallback — which is also why the generated section structure is byte-for-byte comparable to `index-en.html`, and therefore why the post-processing anchors hold for both.
- Two later steps run *after* the chrome is Romanian and depend on it: `postprocess_acknowledgments.py` anchors `ro` on the Romanian opening of Widoco's tool-credits paragraph (`ANCHORS["ro"]`, kept in sync with the `ackText` entry of `chrome-ro.yaml`), and `postprocess_i18n_marker.py` writes a Romanian tooltip (`TOOLTIP["ro"]`).

Romanian is fed its own overlay (`i18n/CAO_CRM-1.0-i18n-ro.ttl`) merged into its own temporary RDF copy, deliberately **not** folded into the fr/es merge: the en/fr/es passes keep receiving exactly the input they received before Romanian existed, so adding a language can never perturb the three pages already published. (Verified: after wiring Romanian in, `index-{en,fr,es}.html` came back byte-identical and the three PDFs differed only in their embedded creation timestamp.)

**Review status: complete.** Romanian went through two review passes by **[Roxana Patras](https://dhl.uaic.ro/taqwa/elementor-page-2114/members-2/)** (Universitatea „Alexandru Ioan Cuza”, Iaşi, Romania), a native speaker. The first, returned 2026-09-01, covered the 130 glossary terms, the introduction, the abstract, the description and the acknowledgments: 34 labels and 88 definitions corrected, 6 entries of the pivot glossary settled. The second, returned 2026-09-09, covered the interface strings of `chrome-ro.yaml` together with the cover-page subtitle and the dagger tooltip, which had not existed at the time of the first: 24 strings corrected, the prose blocks and the front matter approved unchanged. Nothing Romanian on the published page is now unreviewed. She is credited as a co-author of the corresponding Nakala deposits for both passes.

### Portuguese: the one language the sources already speak

Portuguese is the opposite case to Romanian, and the contrast is worth keeping in mind when reading
the generated page. Widoco 1.4.25 **does** ship `widoco/pt.properties` and LODE **does** ship
`lode/pt.xml`, so the section headings, cross-reference labels, navigation and legend come out in
Portuguese from the tools themselves — `pt` needs no interface post-processing of its own, unlike
Romanian, and none is provided. And CIDOC-CRM publishes an official Portuguese `rdfs:label` for **76 of the 130
terms**, so `docs/i18n/CAO_CRM-1.0-i18n-pt.ttl` supplies only the remaining **54 labels**, plus the
**89 definitions** (no source translates a `rdfs:comment` in any language, not even English-native
terms). That is why `postprocess_i18n_marker.py` reports **105** marked entities on `index-pt.html`
and not 130: the dagger marks only what the overlay actually contributed. Any statement of the form
"no term has an official label in this language", true for Romanian and Italian, is false here.

Two strings in the pt bundle are the tools' own and slightly off — Widoco writes "Data de criaçao"
(missing the tilde) and LODE writes "tem sub classes" / "tem super classes" as two words. They are
upstream text, not ours; left as they are rather than post-processed, since inventing a patch for
another project's language pack is how the Romanian complexity started.

**Known limitation of the source models themselves (not a build issue):** CIDOC-CRM's official RDFS release only provides labels in seven languages (German, Greek, English, French, Portuguese, Russian, Chinese) — **no Spanish label exists for any CIDOC-CRM/LRMoo/CRMdig term**, and no definition (`rdfs:comment`) is translated in any language, not even for CIDOC-CRM's own native terms. Left unaddressed, `index-es.html` and `index-fr.html` would show large stretches of untranslated English. Per `decisions/fr/ADR-002-idiomas-LRMoo-CRMdig.md`, adding an official-looking translation directly to `ontology/CAO_CRM-1.0.rdf` would be content CAO_CRM originates on its own, not something taken from an official source.

**Handled for the generated documentation via `docs/i18n/`:** separate translation overlays (`docs/i18n/CAO_CRM-1.0-i18n.ttl` for French/Spanish, `docs/i18n/CAO_CRM-1.0-i18n-ro.ttl` for Romanian) supply labels and definitions for exactly these gaps, merged into a *temporary* copy of the ontology only at `build.sh` time — `ontology/CAO_CRM-1.0.rdf` itself is never touched. Every label/definition sourced from an overlay is marked with a small dagger (†) and tooltip in the generated HTML (`postprocess_i18n_marker.py`), so a reader can always tell official CIDOC-CRM content from CAO_CRM's own translation. Romanian has no official label for any of the 130 terms, so on `index-ro.html` every term carries the dagger. See `docs/i18n/README.md` for the full layout, the regeneration command, and how to add another language.

**Code-prefixing (`postprocess_codes.py`) runs on all four files** — it keys off each term's IRI, not its label text, so it works identically regardless of language.

## Landing page (`site/index.html`)

Widoco itself never writes a plain `index.html` — only `index-{en,fr,es,ro}.html` — while GitHub/GitLab Pages serves exactly `public/index.html` at the site root; without one, visiting the root would 404 even though the four real pages exist one path segment away. `build.sh` therefore generates a small static `site/index.html` at the end of every run — a one-page language picker linking to the four files and their PDFs, no Widoco involvement, regenerated in full (never hand-edited) on every build so it never drifts from the actual set of languages produced.
