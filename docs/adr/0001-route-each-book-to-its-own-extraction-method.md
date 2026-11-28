---
id: nubian-adr-0001
type: adr
product: nubian
summary: Each book gets the extraction method its layout needs; the single local-GPU pipeline was dropped for Datalab OCR plus per-book parsers.
status: accepted
sources: ["3bf117f", "abc13ba", "cc5bcb2", "blog-post.md (local draft)"]
last_verified: 2026-11-28 f69a18b
---

# 0001 — Route each book to its own extraction method

## Context

The first pipeline (`3bf117f`) tried to handle Armbruster, the hardest book, with local Chandra OCR
and one large rule parser. It lost every ˘ and mis-segmented entries while its output still looked
plausible.

## Decision

Pick the method per book by its layout. Table-like and born-digital pages (Sambaj, Satzinger,
proverbs) use the Datalab OCR API plus a small deterministic parser. Layouts that OCR breaks get
vision LLMs or column splitting (ADRs 0002, 0003). Every book's output maps into one shared
`NubianEntry` schema (`pipeline-api/unified_schema.py`).

## Consequences

- Five pipelines to maintain instead of one, but each stays small.
- The prototype stays in the repo as a reference only, now at `archive/prototype/`.
- Datalab costs credits. Runs now fail when a column fails (`e5c8112`) instead of passing silently.
