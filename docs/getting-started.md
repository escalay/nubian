---
id: nubian-getting-started
type: runbook
product: nubian
summary: From a fresh clone to exploring the corpus, running the checks, and (with books and API keys) re-running extraction; lists every environment variable.
sources: [".env.example", "pyproject.toml", "pipeline-api/env.py", "pipeline-llm/src/env.ts", ".gitignore"]
last_verified: 2026-11-28
---

# Getting started

What you can do depends on what you have. A fresh clone has the code and the merged corpus, but not
the source PDFs or the intermediate extraction files.

| Level | You can | You need |
|---|---|---|
| 1. Explore | Read and query all 14,140 entries | git, and optionally `jq` or Python |
| 2. Check | Run the DMLex readiness check and the tests | Python 3.10+ and [uv](https://docs.astral.sh/uv/) |
| 3. Rebuild | Regenerate `output/corpus/` with `corpus/merger.py` | nothing extra: the extraction JSON is in git |
| 4. Extract | Re-run OCR or LLM extraction on the books | the PDFs in `books/`, API keys, Node 20.12+ |

What's in git: code, docs, and all extraction output as JSON and OCR HTML (about 60 MB). What isn't:
the book PDFs and the page images rendered from them (about 1.1 GB), because both are copies of
copyrighted books. Level 4 regenerates the images from your own PDFs.

## 1. Explore the corpus

```bash
git clone https://github.com/escalay/nubian.git
cd nubian
```

Start with [output/corpus/README.md](../output/corpus/README.md). A few queries:

```bash
# entries per book
jq '.metadata.stats.source_counts' output/corpus/unified_corpus.json

# one entry, with its book and page
jq '.entries[] | select(.id == "armbruster_19_43")' output/corpus/unified_corpus.json

# words two or more books agree on
jq -r '.canonical_words[:5][] | "\(.canonical_headword)  \(.english | join(", "))"' output/corpus/canonical_words.json
```

## 2. Run the checks

```bash
python3 dmlex/readiness.py
uv run --no-project --with jsonschema==4.26.0 python -m unittest discover -s dmlex/tests
```

All tests run on a fresh clone, including the one that compares the full proverb export with
`output/proverbs/`.

## 3. Rebuild the corpus

`corpus/merger.py` reads every book's extraction output from `output/<book>/`. The JSON it needs is
in git, so this works on a fresh clone with no keys and no API calls:

```bash
python3 corpus/merger.py all
```

On a fresh clone, `unified_corpus.json` and `canonical_words.json` come out identical to the
committed ones. `output/qa_report.json` reports one expected error,
`armbruster_missing_column_images`, because page images aren't in git. Ignore that, and don't commit
the rebuilt manifest or QA report from a clone. See [corpus/README.md](../corpus/README.md) for the
individual steps.

## 4. Re-run extraction

**Books.** The PDFs aren't in the repo, because they're copyrighted. Get your own copies and put
them in `books/` under the file names the scripts expect (see each script's docstring), for example
`books/murray1923.pdf`.

**Dependencies.**

```bash
uv sync                          # Python: datalab-python-sdk, python-dotenv, pypdfium2, pillow
cd pipeline-llm && npm install   # TypeScript: funcai, zod, tsx
```

**Environment variables.** Copy the template and fill in only what you need:

```bash
cp .env.example .env
```

| Variable | Needed for | Get it from |
|---|---|---|
| `DATALAB_API_KEY` | OCR: every `*_pipeline.py` and `stage1_ocr_api.py` in `pipeline-api/` | [datalab.to](https://www.datalab.to) |
| `OPENROUTER_API_KEY` | LLM extraction: `pipeline-llm/src/*.ts` and `pipeline-api/run_armbruster_llm_pages.py` | [openrouter.ai/keys](https://openrouter.ai/keys) |

These are the only two variables the code reads. Both helpers, `pipeline-api/env.py` and
`pipeline-llm/src/env.ts`, load `.env` from the repo root, let a variable exported in your shell
win, and stop with a hint if a key is missing. `.env` is git-ignored; never commit a key.

**Run.** Scripts in `pipeline-api/` and `pipeline-llm/` run from inside their own folder. Each
folder's README lists the scripts and what they write:
[pipeline-api/README.md](../pipeline-api/README.md), [pipeline-llm/README.md](../pipeline-llm/README.md).
Every page writes its own file, so an interrupted run picks up where it stopped. Every run costs API
credits.

## Where to go next

- [CONTEXT.md](./CONTEXT.md): current state and what's open.
- [invariants.md](./invariants.md): rules to keep when changing a parser, the merger or an export.
- [dmlex/README.md](../dmlex/README.md): the dictionary export.
