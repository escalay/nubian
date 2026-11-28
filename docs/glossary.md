---
id: nubian-glossary
type: glossary
product: nubian
summary: Canonical nubian terms — ˘, attestation codes, unified corpus vs canonical words, candidate vs held, attested vs enriched.
sources: ["output/corpus/source_conventions/*.json", "output/corpus/canonical_words.json (metadata)", "dmlex/README.md"]
last_verified: 2026-11-28 f69a18b
---

# Glossary — nubian

- **˘ (liaison / breve)**: Armbruster's sign that neighbouring written words are spoken without a
  break. About one pixel tall on the scans. (source: `armbruster_lexicon_conventions.json`)
- **Variety code**: a book's dialect label (D Dongolawi, K Kenzi, M Mahas, F Fadijja, FM
  Fadijja-Mahas/Nobiin, ON Old Nubian, Mid Midob, Dai Dair…). The full list is in
  `language_varieties.json`.
- **Shared attestation (KD, KM, DM, KDM)**: Murray's mark for a form found in several varieties.
  It expands to one form per member variety. (source: `murray_dictionary_conventions.json`)
- **Source record**: one entry as one book prints it, with its own ID (`armbruster_19_43`). The unit
  of `unified_corpus.json`.
- **Unified corpus**: all 14,140 source records in one shape, with cross-reference clusters.
  (source: `output/corpus/unified_corpus.json`)
- **Canonical word**: a proposed match of the same word across two or more books, found by normalized
  spelling and overlapping English glosses. Not reviewed by hand. (source: `canonical_words.json`)
- **Canonical extraction (Murray)**: the LLM prompt that also adds Arabic, IPA, categories,
  difficulty and example sentences. Not the same thing as "canonical word". (source: `df14510`)
- **Enriched field**: a value the LLM added that isn't printed in the book (for example Murray's IPA
  or generated examples). Today it isn't marked apart from printed fields. (source: `df14510`, notes.md)
- **DMLex**: OASIS DMLex 1.0, the JSON standard for dictionaries that the export targets. See ADR 0005.
- **Candidate / held**: for the DMLex readiness check, a candidate can be exported without guessing; a
  held record needs a language, headword or meaning rule first. (source: `dmlex/README.md`)
