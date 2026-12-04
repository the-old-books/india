<!-- logos:status:start -->
# Mahabharata

- 🟢 Edition directories, shared PDF/EPUB/print tools, front cover and publication wraps configured.
- 🟢 Requested repository: [cltk/sanskrit_text_sacred_texts](https://github.com/cltk/sanskrit_text_sacred_texts) in `src/sanskrit_text_sacred_texts`. Commit `586185ccbb50d3afbd1579991b4135bf69a9e94f`.
- 🟢 Additional source: `src/itihasa`, commit `37df077a80c83dbba1598afbdb079674b9bf6daa`.
- 🟢 Additional source: `src/itihasa-original`, commit `a9e3807cdd20d46a0757f6d94760b92eefd46464`.
- 🟢 Structure: 18 parvas, source chapters, paired passage ordinals; canonical shloka numbering is not asserted.
- 🟢 Text: 69,051 editorial passages, 69,051 paired passages, 2,110 chapters/sections.
- 🟢 Import: All 18 books in the ordered Itihāsa/Dutt source: 2110 chapters, 73659 paired passages. Chapter files and passage IDs are dataset-order positions; source_chapter preserves OCR labels (including duplicates and 1O). These are not newly asserted canonical shloka numbers. OCR and the published alignment need editorial review.
- 🟢 Script: Brahmi is a modern mechanical transliteration using indic-transliteration 2.3.82; upstream Devanagari is retained in ot_devanagari and source files. It is not an ancient manuscript witness. Unmapped source marks retain a Devanagari fallback glyph.
- 🟢 TeX: `\Verse` blocks; 34 deterministic print volume(s), split only between chapters; see `volumes.json.gz`.
- ⚪ Reading PDFs: 0/2 validated build targets.
- ⚪ EPUBs (EPUBCheck): 0/2 validated build targets.
- ⚪ KDP monochrome paperback and color hardcover: 0/2 validated build targets.
- ⚪ Lulu monochrome paperback and color hardcover: 0/2 validated build targets.
- ⚪ Earlier artifacts belong to the previous text/layout. Current sources have not been rebuilt; run an explicit artifact target when a build is wanted.
- 🟢 Passage review: mean 33.61 English words; original source references retained separately from automatic chapter-local verse numbers.
- 🟢 Shared We-style verse columns: English left, original right; black text with red commentary. Monochrome uses slanted English and upright black commentary.
- 🟢 The final TeX argument is editable commentary; normalization preserves it and EPUB reads it. Empty slots contain two newlines.
- ⚪ OCR and the upstream passage alignment need human proofreading; draft status does not omit the work.
- ⚪ Final visual proof, translation/boundary corrections, and comparison with the publisher’s current cover template remain editorial release work. Local build validation does not upload anything.

English: [Manmatha Nath Dutt; ordered Itihāsa parallel corpus (OCR and alignment unreviewed)](https://github.com/rahular/itihasa/tree/gh-pages/res).

From this directory: `make suite` builds the package; `make pdf`, `make ebook`, `make kdp`, `make lulu`, `make kdp-hardcover`, and `make lulu-hardcover` build individual formats. Reading PDF/EPUB accept `-bw`; paperbacks always use monochrome and hardcovers always use color. Legacy print `-bw` aliases follow the binding. `make` alone shows help. See [the shared guide](../README.md).
<!-- logos:status:end -->
