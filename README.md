# Nubian Lexicographic Corpus

Nubian is an endangered group of languages spoken along the Nile in Sudan and southern Egypt. Its
best documentation sits in old printed dictionaries that no search engine, app or model can read.
This repo extracts five of them into one structured JSON corpus. Every entry keeps the book and page
it came from. The corpus is meant to power a Nubian learning app.

**New here?** Read [docs/CONTEXT.md](docs/CONTEXT.md) for the current state, the rules and the
history. Agents start at [AGENTS.md](AGENTS.md).

```mermaid
flowchart LR
  books["5 printed books<br/>(scanned PDFs)"] --> extract["Extraction<br/>OCR or LLM vision,<br/>one method per book"]
  extract --> stages["output/&lt;book&gt;/<br/>every stage kept"]
  stages --> merger["corpus/merger.py"]
  merger --> corpus["unified_corpus.json<br/>14,140 source records"]
  corpus --> canonical["canonical_words.json<br/>279 cross-book matches"]
  corpus --> app["output/app/<br/>flashcards, search index"]
  corpus --> dmlex["dmlex/<br/>DMLex dictionaries"]
```

## The books

| Book | Author, year | Varieties | Entries in the corpus | Extracted by |
|---|---|---|---:|---|
| Dongolese Nubian: A Lexicon | C.H. Armbruster, 1965 | Dongolawi | 8,218 (pp. 18–222) | 4x column split, then OCR + parser (pp. 18–103) or LLM (the rest) |
| An English-Nubian Comparative Dictionary | G.W. Murray, 1923 | Kenzi, Dongolawi, Mahas, Dair, Midob… | 3,517 | Gemini vision |
| The Nubian Dictionary (القاموس النوبي) | Youssef Sambaj | Kenzi-Dongolawi, Fadijja-Mahas | 1,664 | OCR + parser |
| Short Archaeological Wordlist | Helmut Satzinger, 2018 | Nobiin | 241 | OCR + parser |
| Nubian Proverbs (Fadijja/Mahas) | Maher Habbob, 2020 | Fadijja-Mahas | 500 | OCR + parser |
| **Total** | | | **14,140** | |

Counts come from `output/corpus/unified_corpus.json`, checked 2026-11-28.

## Repo map

| Folder | What's there |
|---|---|
| [`pipeline-api/`](pipeline-api/README.md) | Python: Datalab OCR, one parser per book, the shared entry schema |
| [`pipeline-llm/`](pipeline-llm/README.md) | TypeScript: Gemini vision extractors for Murray and Armbruster |
| [`corpus/`](corpus/README.md) | The merger that turns every book's output into one corpus |
| [`output/corpus/`](output/corpus/README.md) | The merged corpus |
| [`dmlex/`](dmlex/README.md) | Exports to the OASIS DMLex dictionary standard |
| [`docs/`](docs/CONTEXT.md) | Knowledge base: decisions, rules, timeline, open work |
| [`archive/`](archive/README.md) | Superseded code, kept for reference |

The full annotated tree, including the local-only folders, is in [docs/structure.md](docs/structure.md).

## How each book is extracted

No single method worked for every book, so each one gets the method its page layout needs
([ADR 0001](docs/adr/0001-route-each-book-to-its-own-extraction-method.md)):

```mermaid
flowchart TD
  layout{"What does the page look like?"}
  layout -->|"clean table or born-digital<br/>Sambaj, Satzinger, Proverbs"| ocr["Datalab OCR<br/>+ regex parser"]
  layout -->|"two columns OCR merges<br/>Murray"| llm["Gemini vision<br/>+ Zod schema"]
  layout -->|"three dense columns, tiny ˘<br/>Armbruster"| split["Split into columns at 4x"]
  split -->|"pp. 18–103"| ocr
  split -->|"pp. 104–222"| llm
```

**The ˘ problem.** Armbruster marks words spoken together with a ˘ about one pixel tall. Full-page
OCR drops it. Cut into single columns at 4x resolution, the OCR sees it (as `<sub>⌣</sub>`, which
the parser turns back into `˘`), and so does the LLM. Details are in
[ADR 0003](docs/adr/0003-split-armbruster-into-4x-columns.md).

## Quick start

A fresh clone has the code and the merged corpus, and needs no keys to explore it:

```bash
git clone https://github.com/escalay/nubian.git && cd nubian
jq '.metadata.stats.source_counts' output/corpus/unified_corpus.json
python3 dmlex/readiness.py            # which records can go to DMLex as they are
```

The extraction output (JSON and OCR text) is in git too, so `python3 corpus/merger.py all` works
on a fresh clone. Page images stay local. Re-running
extraction needs your own copies of the books and API keys: copy [`.env.example`](.env.example) to
`.env` and fill in `DATALAB_API_KEY` (OCR) or `OPENROUTER_API_KEY` (Gemini). Those runs cost money.
The full walkthrough is in **[docs/getting-started.md](docs/getting-started.md)**.

## History

```mermaid
timeline
  title How the corpus came together (2026)
  27 Mar : Local GPU prototype : ˘ lost, entries mis-segmented
  28 Mar : Datalab OCR and per-book parsers : Gemini vision for Murray (3,517) : Armbruster split into 4x columns
  29–30 Mar : README : API keys moved to the environment
  25 Apr : Unified corpus merger : Armbruster finished with LLM column reads
  28 Nov : Source conventions committed : DMLex export of 500 proverbs : In-repo KB in docs/
```

Commit by commit: [docs/timeline.md](docs/timeline.md).

## What's next

1. **Export the remaining words to DMLex.** 5,457 records are ready; 8,183 need a language or
   meaning rule first ([dmlex/README.md](dmlex/README.md)).
2. **Mark which fields the LLM added.** Murray's entries mix printed glosses with generated Arabic,
   IPA and examples.
3. **Build the learning app:** flashcards, quizzes, sentence building from the 500 proverbs, dialect
   comparison.

The full list is in [docs/notes.md](docs/notes.md).

## Tech stack

- Python 3.10+ for OCR, parsing and the merger. Dependencies are in `pyproject.toml`.
- TypeScript with [funcai](https://github.com/AbdallahAHO/funcai) and Zod for LLM extraction.
- [Datalab API](https://www.datalab.to) for OCR, and Google Gemini 3 Flash through OpenRouter.
- pypdfium2 and Pillow to render PDF pages to images.
