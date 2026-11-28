# pipeline-api

Python scripts that turn each book's PDF into structured JSON. Most use the
[Datalab](https://www.datalab.to) OCR API and then a deterministic parser. The folder also holds the
shared entry schema. The corpus merger used to live here and is now in [`corpus/`](../corpus/README.md).

## Before you run anything

1. Install the dependencies from the repo root: `uv sync` (see `pyproject.toml`).
2. Put `DATALAB_API_KEY` in `pipeline-api/local.env` (git-ignored) or in your environment. Scripts
   load `local.env` from the current folder, so **run them from inside `pipeline-api/`**.
3. The PDFs live in `../books/` (git-ignored).

OCR runs cost Datalab credits. Every stage caches its output under `../output/<book>/`, so a rerun
skips pages that are already done unless told otherwise.

## Scripts by book

| Book | Script | What it does | Writes to |
|---|---|---|---|
| Sambaj | `sambaj_pipeline.py` | Page screenshots, OCR with table detection, parse the 6-column table | `output/sambaj/sambaj_dictionary.json` |
| | `sambaj_manual_fixes.py` | Corrections found by comparing parsed entries with the page images | `…_clean.json` |
| | `sambaj_enrich.py` | Section labels, verb grouping, typo fixes, consistent romanization | `…_v2.json` |
| | `sambaj_schema.py` | Sambaj's own entry shape (imported by the pipeline) | — |
| Satzinger | `satzinger_pipeline.py` | OCR the born-digital tables, group by topic | `output/satzinger/satzinger_parsed.json` |
| Proverbs | `proverbs_pipeline.py` | Split each proverb into script, transliteration, literal English and meaning | `output/proverbs/proverbs_parsed.json` |
| Murray | `murray_pipeline.py` | OCR + parser. Superseded by the LLM read in `pipeline-llm/` and kept as a baseline | `output/murray/murray_parsed*.json` |
| Armbruster | `armbruster_pipeline.py` | OCR the 4x column images, then parse them (`ocr`, `parse` or `all`) | `output/armbruster/ocr-columns/`, `parsed/` |
| | `run_armbruster_llm_pages.py` | Runs the TypeScript column reader one page at a time, with a timeout and retries | `output/armbruster/llm-columns/` |
| All | `unified_schema.py` | The shared `NubianEntry` shape that the Satzinger, proverbs and Murray parsers write | — |
| — | `stage1_ocr_api.py` | First full-page Armbruster OCR script. Superseded by the column approach | `output/armbruster/html/` |

Example, from inside `pipeline-api/`:

```bash
python proverbs_pipeline.py -i "../books/Nubian Proverbs (Fadijja_Mahas) - Maher Habbob.pdf" -o ../output/proverbs
python armbruster_pipeline.py parse --page-range 18-103
```

Each script's docstring has its full usage.

## Gaps

- The script that cut Armbruster's pages into the 615 column images isn't in the repo. Only its
  output exists, in `output/armbruster/columns/`.
- Sambaj keeps its own schema (`sambaj_schema.py`); the merger maps it into the corpus shape.
- There are no tests here. The only tests are in `dmlex/tests/`.
