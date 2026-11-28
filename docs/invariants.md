---
id: nubian-invariants
type: invariant
product: nubian
summary: Rules that must always hold — keep ˘, keep source records and provenance, never treat shared codes as dialects, never put keys in code.
sources: ["output/corpus/source_conventions/*.json", "corpus/merger.py", "dc4826b", "dmlex/README.md"]
last_verified: 2026-11-28 f69a18b
---

# Invariants — nubian

1. **Keep the ˘ (liaison) sign in display forms.** It shows that neighbouring written words are
   spoken as one. OCR returns it as `<sub>⌣</sub>`, and the parser turns that back into `˘`. Never
   strip or replace it. (source: `3754736`, `armbruster_lexicon_conventions.json`)
2. **Every corpus entry keeps its source ID, book and page.** Merging and matching link records to
   each other. They never replace or drop the original record. (source: `e5c8112`, ADR 0004)
3. **KD, KM, DM and KDM are shared-attestation markers, not dialects.** They expand to their member
   varieties with `attestation_scope: shared`. The original code is kept. (source: `f69a18b`, `murray_dictionary_conventions.json`)
4. **Armbruster entries are Dongolawi unless another variety code is marked.** (source: `armbruster_lexicon_conventions.json`)
5. **Murray's right-hand Arabic, Hamitic, Semitic and Nilotic material is comparative evidence, not a
   Nubian gloss.** (source: `murray_dictionary_conventions.json`)
6. **Never guess a pairing or a language.** If meanings and translations aren't explicitly paired, or
   a record's language is unclear, hold the record with a reason rather than export a guess. Passing a
   schema doesn't catch a wrong guess. (source: `dmlex/README.md`)
7. **API keys come from the environment only.** No fallback keys in code. (source: `dc4826b`)
8. **Never commit book PDFs or page images.** `books/*.pdf` and `output/**/*.png` are scans of
   copyrighted books and stay local. Extraction JSON and OCR HTML are tracked. (source: `.gitignore`)
