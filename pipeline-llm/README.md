# pipeline-llm

TypeScript extractors that send page or column images to Google Gemini 3 Flash
(`google/gemini-3-flash-preview` through OpenRouter) and get back JSON that matches a Zod schema.
They use [funcai](https://github.com/AbdallahAHO/funcai). This is how Murray was extracted, and most
of Armbruster ([ADR 0002](../docs/adr/0002-llm-vision-for-murray.md)).

## Before you run anything

1. `npm install` inside `pipeline-llm/`. Node 20.12 or newer.
2. Set `OPENROUTER_API_KEY` in the repo-root `.env` (copy `.env.example`) or in your shell.
   `src/env.ts` loads it; a shell variable wins over the file.
3. **Run from inside `pipeline-llm/`.** Paths like `../output/murray/screenshots` resolve from here.
4. The page screenshots and column images must already exist under `../output/<book>/`. The Python
   pipelines and the column split produce them.

Every run costs OpenRouter credits. Each page writes its own JSON, so an interrupted run picks up
where it stopped.

## Scripts

| Script | Approach | Reads | Writes |
|---|---|---|---|
| `src/murray-extract.ts` | Plain vision: image in, entries out | `output/murray/screenshots/` | `output/murray/llm/` |
| `src/murray-hybrid.ts` | Image plus OCR HTML as a layout hint, with thinking | screenshots + `html/` | `output/murray/llm-hybrid/` |
| `src/murray-canonical.ts` | Hybrid plus LLM-added Arabic, IPA, categories, difficulty and examples (18 fields). **The version the corpus uses** | screenshots + `html/` | `output/murray/llm-canonical/` |
| `src/armbruster-columns.ts` | One column image at a time, so the ˘ stays visible. **Used for Armbruster pp. 104–222** | `output/armbruster/columns/` | `output/armbruster/llm-columns/` |
| `src/armbruster-canonical.ts` | Full-page read. Superseded by the column reader; it calls the archived prototype's `.venv` | PDF + screenshots | `output/armbruster/llm-canonical/` |

```bash
npx tsx src/murray-canonical.ts --pages 49-52
npx tsx src/armbruster-columns.ts --pages 104-104
```

For long Armbruster runs, use `pipeline-api/run_armbruster_llm_pages.py`, which calls
`armbruster-columns.ts` page by page with a timeout.

## Watch out

The canonical prompt adds fields that aren't printed in the book (Arabic, IPA, generated examples).
Nothing in the output marks them as LLM-added yet; see [docs/notes.md](../docs/notes.md).
