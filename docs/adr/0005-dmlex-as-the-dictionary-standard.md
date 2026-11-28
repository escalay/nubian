---
id: nubian-adr-0005
type: adr
product: nubian
summary: Exports target OASIS DMLex 1.0 JSON, validated against the pinned official schema and the source records; unclear records are held, not guessed.
status: accepted
sources: ["dmlex/README.md", "dmlex/proverbs.py", "dmlex/readiness.py"]
last_verified: 2026-11-28 f69a18b
---

# 0005 — DMLex as the dictionary standard

## Context

The corpus needed a standard shape that a dictionary or learning app can consume. The options
weighed were DMLex (dictionaries and apps), TEI Lex-0 (scholarly editions of each book) and CLDF
(comparing varieties).

## Decision

Export to [OASIS DMLex 1.0](https://docs.oasis-open.org/lexidma/dmlex/v1.0/dmlex-v1.0.html) JSON.
One dictionary per source language. Validate against the vendored schema (checksum-pinned) and
compare with the source records. Spellings from different books stay as separate entries, linked by
a relation. The 500 proverbs go first: the literal translation goes in `headwordTranslations`, the
meaning in `headwordExplanations`.

## Consequences

- The proverbs are done. 5,457 non-proverb candidates are ready, and 8,183 are held until language
  and meaning rules exist.
- DMLex has no field for where each spelling or meaning came from, so `unified_corpus.json` stays
  the source of truth.
- Details and commands are in `dmlex/README.md`.
