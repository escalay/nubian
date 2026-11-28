---
id: nubian-adr-0004
type: adr
product: nubian
summary: The unified corpus keeps every source record with provenance; cross-book matches are a separate, conservative layer with review and rejected lists.
status: accepted
sources: ["e5c8112", "f69a18b", "corpus/merger.py", "output/corpus/canonical_words.json (metadata)"]
last_verified: 2026-11-28 f69a18b
---

# 0004 — Merge without losing source records

## Context

The same word appears in several books with different spellings (*abág* in Armbruster, *abāg* in
Murray) and dialect codes. Merging on spelling alone would erase which book said what.

## Decision

The merger (`corpus/merger.py`, first added as `pipeline-api/unified_corpus_merger.py`) normalizes every book into one corpus of **source records** (14,140),
each with its book, page and ID. Cross-book matching (`canonical` step) is a separate layer. It
needs two or more sources, splits homographs by English gloss overlap, keeps every spelling, and
writes `needs_review` and `rejected_candidates` instead of guessing. Shared dialect codes expand per
variety with the original code kept (`f69a18b`).

## Consequences

- All extraction JSON and OCR HTML is tracked (since 2026-11-28; before that only `output/corpus/`).
- The 279 canonical words are suggestions until someone reviews them.
- The corpus can be rebuilt from a clone; only page images stay local.
