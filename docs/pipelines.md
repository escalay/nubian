---
id: nubian-pipelines
type: runbook
product: nubian
summary: How each book is extracted, the commands to rebuild the corpus, required keys, and where every stage writes.
sources: ["README.md", "corpus/merger.py (main)", "pipeline-api/run_armbruster_llm_pages.py", "dmlex/README.md"]
last_verified: 2026-11-28 f69a18b
---

# Pipelines

## Which method each book uses

| Book | Layout problem | Method | Code |
|---|---|---|---|
| Sambaj | Clean table | Datalab OCR + regex parser + enrichment + manual fixes | `pipeline-api/sambaj_*.py` |
| Satzinger | Born-digital | Datalab OCR + topic parser | `pipeline-api/satzinger_pipeline.py` |
| Habbob proverbs | Simple | Datalab OCR + proverb parser | `pipeline-api/proverbs_pipeline.py` |
| Murray | Two columns that OCR merges | Gemini vision, canonical prompt, OCR HTML as a hint | `pipeline-llm/src/murray-canonical.ts` |
| Armbruster | Three dense columns, tiny ˘ | Split into columns at 4x, then OCR + parser (pp. 18–103) or LLM (the rest) | `pipeline-api/armbruster_pipeline.py`, `pipeline-api/run_armbruster_llm_pages.py`, `pipeline-llm/src/armbruster-columns.ts` |

## Keys

- `DATALAB_API_KEY` for OCR (`pipeline-api/`).
- `OPENROUTER_API_KEY` for Gemini through OpenRouter (`pipeline-llm/`, `run_armbruster_llm_pages.py`).
- Put them in the repo-root `.env` (template: `.env.example`) or export them. `pipeline-api/env.py`
  and `pipeline-llm/src/env.ts` load them; a shell variable wins. No keys in code (`dc4826b`).
  Setup walkthrough: [getting-started.md](./getting-started.md).

## Rebuild the corpus (no API calls)

From the repo root, with the local `output/<book>/` stages present:

```bash
python corpus/merger.py all
```

`all` runs the steps below. Each one can also be run on its own:

| Step | Writes |
|---|---|
| `refresh-murray` | `output/murray/llm-canonical/murray_canonical.json` from the per-page files |
| `source-conventions` | `output/corpus/source_conventions/*.json` |
| `manifest` | `output/manifest.json` |
| `qa` | `output/qa_report.json` |
| `merge` | `output/corpus/unified_corpus.json` |
| `canonical` | `output/corpus/canonical_words.json` |
| `app-datasets` | `output/app/*.json` (flashcards, search index, dialect comparison, proverb sentences) |
| `source-sampling` | `output/corpus/source_sampling_report.json` |

## DMLex

See [../dmlex/README.md](../dmlex/README.md) for the proverb export, its validation, and the readiness check.

## Outputs

Each book keeps every stage (screenshots, OCR HTML, LLM JSON per page, parsed JSON), so any corpus
entry can be traced back to a page image. JSON and OCR HTML are tracked in git, so the corpus can be
rebuilt from a clone. Page images (`*.png`) stay local because they're scans of copyrighted books;
they can be re-rendered from the PDFs (`armbruster_split_columns.py` for the Armbruster columns).
