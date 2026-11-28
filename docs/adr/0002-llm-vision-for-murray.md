---
id: nubian-adr-0002
type: adr
product: nubian
summary: Murray is extracted by Gemini vision with a Zod schema and OCR HTML as a hint; the canonical prompt adds LLM enrichment that isn't yet marked apart.
status: accepted
sources: ["19e1e6c", "df14510", "73518fc", "pipeline-llm/src/murray-canonical.ts"]
last_verified: 2026-11-28 f69a18b
---

# 0002 — LLM vision for Murray

## Context

OCR merged the two columns of Murray's 1923 comparative dictionary. The regex parser (`8c9ad5e`,
`b02ee31`) reached 3,173 entries with cleanup.

## Decision

Send each page image to Gemini 3 Flash through OpenRouter with funcai and a Zod schema. Three
versions were built: plain, hybrid (image + OCR HTML + thinking) and canonical. Canonical is the one
used. It returned 3,517 entries with up to 18 fields, including Arabic, IPA, categories, difficulty
and generated examples.

## Consequences

- Better coverage than OCR, kept per page in `output/murray/llm-canonical/`.
- LLM-added fields sit next to the printed glosses without a marker, a follow-up in notes.md.
- The merger pairs each canonical entry with the raw LLM read (`output/murray/llm/`) so the source's
  own forms and English win (`f69a18b`).
