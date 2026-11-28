# nubian

Five printed Nubian dictionaries turned into one JSON corpus where every entry traces back to a book
page. The learning app isn't built yet.

## Start here

- [docs/CONTEXT.md](docs/CONTEXT.md): current state, reading order, where things live.
- [docs/invariants.md](docs/invariants.md): read before changing a parser, the merger or an export.
- [docs/pipelines.md](docs/pipelines.md): commands, keys, outputs.
- [docs/structure.md](docs/structure.md): every folder, tracked or local, and where `dmlex/` fits.
- `/kb` resolves to `docs/` (in-repo KB). Record decisions as `docs/adr/NNNN-*.md` and follow-ups in
  `docs/notes.md`, then rebuild the index:
  `node ~/.claude/skills/kb/scripts/build-index.mjs docs`.

## Commands (repo root)

```bash
python3 corpus/merger.py all                         # rebuild output/corpus/ from local stages, no API calls
python3 dmlex/readiness.py                           # read-only DMLex coverage of non-proverb records
uv run dmlex/proverbs.py --check                     # validate the local proverb DMLex export
uv run --no-project --with jsonschema==4.26.0 python -m unittest discover -s dmlex/tests
```

Extraction reruns cost money: `DATALAB_API_KEY` (OCR) and `OPENROUTER_API_KEY` (Gemini). Both are
read only through `pipeline-api/env.py` and `pipeline-llm/src/env.ts`, from the shell or the
git-ignored root `.env` (documented in `.env.example`). A new variable goes in all three places.
Ask before running anything that calls them. Setup from a fresh clone: `docs/getting-started.md`.

## Gotchas

- `output/` is tracked as JSON and OCR HTML. Page images (`*.png`, scans of copyrighted books) and
  `books/*.pdf` stay local and must never be committed; losing them means re-rendering from the PDFs.
- `output/corpus/*.json` is generated. Change the merger and regenerate it, never hand-edit the JSON.
  A regenerated `unified_corpus.json` produces a diff of 100k+ lines; commit it with the code that
  caused it.
- Keep `˘` in forms. KD/KM/DM/KDM are shared-attestation markers, not dialects.
- "Canonical" means two things: Murray's LLM prompt (`murray-canonical.ts`) and cross-book matches
  (`canonical_words.json`). Neither has been reviewed by hand.
- `archive/` holds superseded code; don't extend it.
- `pipeline-api/` and `pipeline-llm/` scripts run from inside their own folder (relative paths).
  `corpus/` and `dmlex/` run from the repo root.
- Merger output must stay deterministic. Sort anything built from a set or dict before it reaches
  an ID or an ordering, and check with two different `PYTHONHASHSEED` values.
- Each folder has a README; update it when you change what the folder does.
- `blog-post*.md` are untracked drafts; leave them out of commits.
