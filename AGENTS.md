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
python pipeline-api/unified_corpus_merger.py all     # rebuild output/corpus/ from local stages, no API calls
python3 dmlex/readiness.py                           # read-only DMLex coverage of non-proverb records
uv run dmlex/proverbs.py --check                     # validate the local proverb DMLex export
uv run --no-project --with jsonschema==4.26.0 python -m unittest discover -s dmlex/tests
```

Extraction reruns cost money: `DATALAB_API_KEY` (OCR) and `OPENROUTER_API_KEY` (Gemini). Both
come from the environment only. Ask before running anything that calls them.

## Gotchas

- Only `output/corpus/` is tracked. `output/<book>/` stages and `books/*.pdf` are local, so losing
  them means re-extracting.
- `output/corpus/*.json` is generated. Change the merger and regenerate it, never hand-edit the JSON.
  A regenerated `unified_corpus.json` produces a diff of 100k+ lines; commit it with the code that
  caused it.
- Keep `˘` in forms. KD/KM/DM/KDM are shared-attestation markers, not dialects.
- "Canonical" means two things: Murray's LLM prompt (`murray-canonical.ts`) and cross-book matches
  (`canonical_words.json`). Neither has been reviewed by hand.
- `pipeline/` is the superseded local-GPU prototype; don't extend it.
- `blog-post*.md` are untracked drafts; leave them out of commits.
