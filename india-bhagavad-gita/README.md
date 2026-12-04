<!-- logos:status:start -->
# Bhagavad Gita

- 🟢 Edition directories, shared PDF/EPUB/print tools, front cover and publication wraps configured.
- 🟢 Requested repository: [Tanmaisutrave/BhagavadGita-Dataset](https://github.com/Tanmaisutrave/BhagavadGita-Dataset) in `src/BhagavadGita-Dataset`. Commit `388a7642b6d67e1f710edeab6c1193103f68ce08`.
- 🟢 Structure: 18 chapters, 701 source verse positions including the additional Arjuna question at 13.1.
- 🟢 Text: 606 editorial passages, 606 paired passages, 18 chapters/sections.
- 🟢 Import: 701 of 701 source verse positions covered (13.1 is the additional Arjuna question).
- 🟢 Script: Brahmi is a modern mechanical transliteration using indic-transliteration 2.3.82; upstream Devanagari is retained in ot_devanagari and source files. It is not an ancient manuscript witness. Unmapped source marks retain a Devanagari fallback glyph.
- 🟢 TeX: `\Verse` blocks; 1 deterministic print volume(s), split only between chapters; see `volumes.json.gz`.
- ⚪ Reading PDFs: 0/2 validated build targets.
- ⚪ EPUBs (EPUBCheck): 0/2 validated build targets.
- ⚪ KDP monochrome paperback and color hardcover: 0/2 validated build targets.
- ⚪ Lulu monochrome paperback and color hardcover: 0/2 validated build targets.
- ⚪ Earlier artifacts belong to the previous text/layout. Current sources have not been rebuilt; run an explicit artifact target when a build is wanted.
- 🟢 Passage review: mean 30.26 English words; original source references retained separately from automatic chapter-local verse numbers.
- 🟢 Shared We-style verse columns: English left, original right; black text with red commentary. Monochrome uses slanted English and upright black commentary.
- 🟢 The final TeX argument is editable commentary; normalization preserves it and EPUB reads it. Empty slots contain two newlines.
- ⚪ Final visual proof, translation/boundary corrections, and comparison with the publisher’s current cover template remain editorial release work. Local build validation does not upload anything.

English: [Swami Sivananda (sampled wording matches; full attribution review pending)](https://bhagavadgita.com/).

From this directory: `make suite` builds the package; `make pdf`, `make ebook`, `make kdp`, `make lulu`, `make kdp-hardcover`, and `make lulu-hardcover` build individual formats. Reading PDF/EPUB accept `-bw`; paperbacks always use monochrome and hardcovers always use color. Legacy print `-bw` aliases follow the binding. `make` alone shows help. See [the shared guide](../README.md).
<!-- logos:status:end -->

## Printed verse numbers

The numbers between the double dandas in the Sanskrit come from the
source transcription. They survive in the Brāhmī display and identify
the source verses. The heading numbers address the editable reading blocks,
which can contain several consecutive source verses.

`make check` from the India collection compares the printed numbers with
the source chapter and verse fields and checks that all 606 reading blocks
retain their referenced Sanskrit and English together. This validates the
numbered pairing and text coverage. Translation wording can be collated
separately.
