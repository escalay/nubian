# pipeline-api

Python scripts that turn each book's PDF into structured JSON. Most use the
[Datalab](https://www.datalab.to) OCR API and then a deterministic parser. The folder also holds the
shared entry schema. The corpus merger used to live here and is now in [`corpus/`](../corpus/README.md).

## Before you run anything

1. Install the dependencies from the repo root: `uv sync` (see `pyproject.toml`).
2. Set `DATALAB_API_KEY` in the repo-root `.env` (copy `.env.example`) or in your shell.
   `env.py` loads it; a shell variable wins over the file.
3. **Run the scripts from inside `pipeline-api/`.** Their usage examples use `../books` and `../output`.
4. The PDFs live in `../books/` (git-ignored; bring your own copies).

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
| Armbruster | `armbruster_split_columns.py` | Render pages at 4x and cut each into 3 columns using `armbruster_column_boxes.json`. `--check` compares with the saved images | `output/armbruster/columns/` |
| | `armbruster_pipeline.py` | OCR the 4x column images, then parse them (`ocr`, `parse` or `all`) | `output/armbruster/ocr-columns/`, `parsed/` |
| | `run_armbruster_llm_pages.py` | Runs the TypeScript column reader one page at a time, with a timeout and retries | `output/armbruster/llm-columns/` |
| All | `unified_schema.py` | The shared `NubianEntry` shape that the Satzinger, proverbs and Murray parsers write | — |
| — | `stage1_ocr_api.py` | First full-page Armbruster OCR script. Superseded by the column approach | `output/armbruster/html/` |

Example, from inside `pipeline-api/`:

```bash
python proverbs_pipeline.py -i "../books/Nubian Proverbs (Fadijja_Mahas) - Maher Habbob.pdf" -o ../output/proverbs
python armbruster_split_columns.py --check
python armbruster_pipeline.py parse --page-range 18-103
```

Each script's docstring has its full usage.

## Armbruster column boxes

The original split found each page's gutters by measuring ink density, but that script was never
committed. `armbruster_column_boxes.json` holds the exact x-ranges it chose for pages 18–222,
recovered by matching each of the 615 saved images against a fresh 4x render. Column 1 always starts
at x=70 and column 3 always ends at x=2311; the two gutters move from page to page, and the columns
overlap there by 15–78 px. `armbruster_split_columns.py --check` confirms the boxes still reproduce
every saved image. Cutting pages outside 18–222 needs new boxes.

## Gaps

- Sambaj keeps its own schema (`sambaj_schema.py`); the merger maps it into the corpus shape.
- There are no tests here. The only tests are in `dmlex/tests/`.
