---
id: nubian-context
type: context
product: nubian
summary: Orientation for nubian — load this first. What the repo is, its current state, and where to read next.
sources: ["README.md", "output/corpus/unified_corpus.json (metadata)", "git log 3bf117f..f69a18b"]
last_verified: 2026-11-28 f69a18b
---

# nubian — orientation

## What it is

Five printed Nubian dictionaries and wordlists, turned into one structured JSON corpus. Every entry
can be traced back to its book and page. The corpus is meant to feed a Nubian learning app, which
doesn't exist yet.

## Read in this order

1. **This page** for the current state. Just cloned? [getting-started.md](./getting-started.md) first.
2. [timeline.md](./timeline.md): what was built when, and why the approach changed.
3. [pipelines.md](./pipelines.md): how each book is extracted, the commands, and where the output lands.
   [structure.md](./structure.md) maps every folder, tracked or local.
4. [invariants.md](./invariants.md): rules any change must keep.
5. [adr/](./adr/): the five decisions that shaped the repo.
6. [notes.md](./notes.md): open follow-ups and known stale docs.
7. [glossary.md](./glossary.md): terms (˘, attestation codes, canonical word, held record).

The DMLex export has its own guide in [../dmlex/README.md](../dmlex/README.md). This KB links to it
rather than repeating it.

## Current state (checked 2026-11-28 at f69a18b)

| Source | Entries in unified corpus | Extracted by |
|---|---:|---|
| Armbruster 1965 (Dongolawi) | 8,218 (pages 18–222) | 3,436 from column OCR + parser (pp. 18–103), 4,782 from LLM column reads |
| Murray 1923 (comparative) | 3,517 | Gemini vision, "canonical" prompt |
| Sambaj (trilingual) | 1,664 | Datalab OCR + parser |
| Satzinger 2018 (wordlist) | 241 (179 words, 33 phrases, 29 greetings) | Datalab OCR + parser |
| Habbob 2020 (proverbs) | 500 | Datalab OCR + parser |
| **Total** | **14,140** | |

- `output/corpus/unified_corpus.json`: all 14,140 source records, 1,263 clusters, 3,444 entries cross-referenced.
- `output/corpus/canonical_words.json`: 279 proposed cross-book matches from 639 source records. The
  matcher labels 220 confirmed and 59 probable; 297 need review and 141 were rejected. **Nobody has
  reviewed these by hand, so this is not a gold set.**
- `output/corpus/source_conventions/`: what each book's dialect codes and signs mean.
- DMLex: 500 proverbs exported and validated. 5,457 of the 13,640 other records could be exported
  as they are; 8,183 need a rule first (see `dmlex/README.md`).
- Not built: the learning app, and a split between fields printed in the book and fields the LLM added.

## Where things live

| Path | What |
|---|---|
| `books/` | Source PDFs (git-ignored) |
| `archive/prototype/` | First local-GPU prototype (Chandra OCR). Superseded, kept for reference |
| `pipeline-api/` | Python: Datalab OCR, per-book parsers, `unified_schema.py` |
| `corpus/` | `merger.py`: books → unified corpus, canonical words, app datasets |
| `pipeline-llm/` | TypeScript: funcai + Gemini vision extractors (Murray, Armbruster columns) |
| `dmlex/` | DMLex export, readiness check, tests, pinned schema |
| `output/<book>/` | Every pipeline stage per book. JSON and OCR HTML tracked, page images local |
| `output/corpus/` | The merged corpus |
| `docs/` | This KB |

## State
- **Source repo:** escalay/nubian
- **Watermark:** see [.state.json](./.state.json).
