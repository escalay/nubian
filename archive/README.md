# archive

Code that's no longer part of the current flow. It's kept so the history in
[docs/timeline.md](../docs/timeline.md) still has something to point to. Don't extend it.

| Path | What it was | Replaced by |
|---|---|---|
| `prototype/` | The first attempt (March 2026): local Chandra OCR on Apple Silicon and one large rule parser for Armbruster. It lost every ˘. | `pipeline-api/` and `pipeline-llm/` ([ADR 0001](../docs/adr/0001-route-each-book-to-its-own-extraction-method.md)) |

Two older scripts still live in their original folders because nothing imports them:
`pipeline-api/stage1_ocr_api.py` (full-page Armbruster OCR) and
`pipeline-llm/src/armbruster-canonical.ts` (full-page Armbruster LLM read, which calls this
prototype's `.venv`).
