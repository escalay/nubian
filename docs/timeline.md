---
id: nubian-timeline
type: reference
product: nubian
summary: Dated history of the repo, phase by phase, with the commit behind each step and why the approach changed.
sources: ["git log 3bf117f..f69a18b", "README.md", "blog-post.md (local draft)"]
last_verified: 2026-11-28 f69a18b
---

# Timeline

## 2026-03-27: first attempt, local GPU

- `3bf117f`: the `pipeline/` prototype (now `archive/prototype/`). Chandra OCR on Apple Silicon plus a 581-line rule parser
  for Armbruster.
- Result: the output looked plausible, but every ˘ was lost and some entries were mis-segmented.
  This led to [ADR 0001](./adr/0001-route-each-book-to-its-own-extraction-method.md).

## 2026-03-28: one route per book

- `abc13ba`: switched to the Datalab OCR API (`pipeline-api/`). Sambaj pipeline, enrichment and manual fixes.
- `cc5bcb2`: the shared `NubianEntry` schema (`unified_schema.py`), plus the Satzinger and proverbs pipelines.
- `8c9ad5e`, `b02ee31`: Murray OCR parser. OCR merged Murray's two columns.
- `19e1e6c`, `df14510`: LLM vision pipeline (`pipeline-llm/`, funcai + Gemini 3 Flash). Three
  versions: plain, hybrid (image + OCR HTML) and canonical (18 fields, with LLM enrichment).
  See [ADR 0002](./adr/0002-llm-vision-for-murray.md).
- `73518fc`: Murray canonical extraction done, 3,517 entries.
- `7bf2f30`, `3754736`: Armbruster pages split into columns at 4x resolution, then OCR and a
  deterministic parser. The ˘ finally shows up (as `<sub>⌣</sub>`). See
  [ADR 0003](./adr/0003-split-armbruster-into-4x-columns.md).

## 2026-03-29 to 03-30: docs and secrets

- `1e8262a`: Armbruster parser falls back to other ways of finding English.
- `ad504ec`: the root README (architecture, status, how to continue).
- `dc4826b`: removed hard-coded API key fallbacks. Keys come from the environment only.

## 2026-03-30 to 04-25: quiet, long-running extraction

No commits. The time went to queued LLM passes, spot checks and parser fixes (per `blog-post.md`).

## 2026-04-25: unified corpus

- `e5c8112`: `unified_corpus_merger.py` (now `corpus/merger.py`), which builds the manifest, QA, merge, canonical words and app
  datasets. `output/corpus/` became the only tracked output. Added `run_armbruster_llm_pages.py`, which
  extracted the remaining Armbruster pages one at a time with retries. Datalab runs now fail when a
  column fails. See [ADR 0004](./adr/0004-merge-without-losing-source-records.md).
- The same day, uncommitted at the time: source conventions, expansion of shared dialect codes,
  pairing of Murray's raw forms, and the sampling report.

## 2026-11-28: conventions committed, DMLex

- `f69a18b`: the April conventions and dialect-evidence work committed, with the corpus regenerated.
- The same day, uncommitted: the `dmlex/` module (500 proverbs exported, a readiness check for the
  rest) and this KB. See [ADR 0005](./adr/0005-dmlex-as-the-dictionary-standard.md).
- Light restructure: the merger moved to `corpus/`, the prototype to `archive/`, `pyproject.toml`
  added, and every folder got a README.
- API keys moved to one root `.env`; getting-started guide added. Extraction output (JSON + OCR
  HTML) tracked in git; page images stay local.
