---
id: nubian-structure
type: reference
product: nubian
summary: Folder-by-folder map of the repo — what each folder holds, which files are tracked, how data moves from books to corpus to DMLex, and local-only disk usage.
sources: ["git ls-files @ af4329d", "ls output/ and books/ on 2026-11-28", "dmlex/README.md"]
last_verified: 2026-11-28 af4329d
---

# Folder structure

```mermaid
flowchart LR
  books["books/<br/>PDFs, local"] --> llm["pipeline-llm/<br/>Gemini vision, TS"]
  books --> api["pipeline-api/<br/>OCR + parsers, Python"]
  llm --> stages["output/&lt;book&gt;/<br/>stages, local"]
  api --> stages
  stages --> merger["corpus/<br/>merger.py"]
  merger --> corpus["output/corpus/<br/>tracked"]
  merger --> app["output/app/<br/>local"]
  corpus --> dmlex["dmlex/<br/>exports"]
  stages -->|"proverbs_parsed.json"| dmlex
```

## Tracked in git

```
nubian/
├── README.md, AGENTS.md, CLAUDE.md    entry points (CLAUDE.md only imports AGENTS.md)
├── pyproject.toml                     Python dependencies (uv)
├── .env.example                       every environment variable, documented; copy to .env (git-ignored)
├── docs/                              this KB: CONTEXT, timeline, pipelines, structure, adr/, notes
├── archive/prototype/                 superseded local-GPU prototype (Chandra OCR); reference only
├── corpus/
│   ├── merger.py                      books → corpus, canonical words, app datasets, conventions
│   └── README.md                      steps, guarantees, known issue
├── pipeline-api/                      Python; run from inside this folder
│   ├── env.py                         reads API keys from the shell or the root .env
│   ├── README.md                      scripts by book, setup
│   ├── stage1_ocr_api.py              first standalone Datalab OCR script (full-page Armbruster); each book pipeline now calls Datalab itself
│   ├── sambaj_*.py                    Sambaj: pipeline, schema, enrichment, manual fixes
│   ├── satzinger_pipeline.py          Satzinger
│   ├── proverbs_pipeline.py           Habbob proverbs
│   ├── murray_pipeline.py             Murray OCR parser (superseded by the LLM read; kept as baseline)
│   ├── armbruster_split_columns.py    Armbruster pages → 3 column images at 4x, from armbruster_column_boxes.json
│   ├── armbruster_pipeline.py         Armbruster column OCR + parser (pp. 18–103)
│   ├── run_armbruster_llm_pages.py    Armbruster LLM column reads, page by page (rest of the book)
│   └── unified_schema.py              the shared NubianEntry shape
├── pipeline-llm/                      TypeScript (npm, tsx): funcai + Gemini through OpenRouter; run from inside
│   ├── README.md                      scripts, which ones the corpus uses
│   └── src/                           env.ts reads OPENROUTER_API_KEY from the shell or the root .env
│                                 murray-{extract,hybrid,canonical}.ts, armbruster-{columns,canonical}.ts
├── dmlex/                             OASIS DMLex 1.0 exports
│   ├── proverbs.py                    500 proverbs → DMLex, validated
│   ├── readiness.py                   read-only: which other records can be exported as they are
│   ├── schemas/                       official schema, checksum-pinned
│   ├── tests/                         unittest, the repo's only tests
│   └── README.md                      the module's own guide; read it before touching dmlex/
└── output/                            extraction output: JSON + OCR HTML tracked, page images local
    ├── <book>/                        every stage per book (see the table below)
    ├── app/                           flashcards, search index, dialect comparison, proverb sentences
    ├── manifest.json, qa_report.json  merger manifest and QA report
    └── corpus/                        the merged corpus
        ├── README.md                  what each file is for
        ├── unified_corpus.json        14,140 source records (~26 MB)
        ├── canonical_words.json       279 proposed cross-book matches
        ├── source_conventions/        what each book's codes and signs mean
        └── source_sampling_report.json  5 sample entries per source, for spot checks
```

## Output per book

| Path | Tracked (JSON + OCR HTML) | Local only (PNG) |
|---|---|---|
| `output/armbruster/` | OCR HTML per column, LLM column JSON, parsed pages | 205 page screenshots, 615 column crops at 4x (~640 MB) |
| `output/murray/` | OCR HTML, parser versions v1–v7, LLM reads (plain, hybrid, canonical) | 189 page screenshots (~400 MB) |
| `output/sambaj/` | OCR HTML, raw / clean / v2 dictionary | page screenshots (~117 MB) |
| `output/proverbs/` | OCR HTML, `proverbs_parsed.json`, `proverbs_dmlex.json` | — |
| `output/satzinger/` | OCR HTML, `satzinger_parsed.json` | — |

The tracked part is about 60 MB. The page images and the book PDFs in `books/` stay local because
they're copies of copyrighted books, and there's no backup of either. The images can be re-rendered
from the PDFs.

## How DMLex fits

`dmlex/` is the last stage and only reads. The proverb export reads
`output/proverbs/proverbs_parsed.json`, because it needs the parser's full transliteration. The
readiness check reads `output/corpus/unified_corpus.json`. Both write only into `output/proverbs/`
or print to the terminal. The corpus stays the source of truth because DMLex can't record which book
each spelling or meaning came from ([ADR 0005](./adr/0005-dmlex-as-the-dictionary-standard.md)).

## Toolchains

- Python: dependencies are in the root `pyproject.toml` (`uv sync`). Run `corpus/` and `dmlex/` from
  the repo root, and `pipeline-api/` scripts from inside their folder. `dmlex/proverbs.py` also
  declares its own dependency inline, for `uv run`.
- TypeScript: `pipeline-llm/` uses npm and runs with `npx tsx`. Its `.gitignore` excludes `package-lock.json`, so installs are not pinned.
- Tests: only `dmlex/tests/`.
