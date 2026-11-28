---
id: nubian-notes
type: note
product: nubian
summary: Running follow-ups and open questions. Newest at top.
sources: ["README.md", "dmlex/README.md", "blog-post.md (local draft)", "output/corpus/unified_corpus.json"]
last_verified: 2026-11-28 f69a18b
---

# Notes & follow-ups — nubian

## 2026-11-28

- **Done:** root README brought up to date (Armbruster complete at 8,218 entries, merger commands,
  diagrams, links to this KB). `AGENTS.md` and a `CLAUDE.md` pointer added.
- **DMLex word export**: export the 5,457 candidates into one dictionary per language, and list the
  8,183 held IDs with their reasons. Validate every file. (source: `dmlex/README.md`)
- **Mark printed fields apart from LLM fields.** Murray's canonical entries mix the book's glosses
  with LLM Arabic, IPA and examples. Downstream tools can't tell which to trust. (source: `blog-post.md`, `df14510`)
- **Nubian script OCR**: on the proverbs, OCR read about 3 in 4 proverbs' Nubian script as Greek
  lookalike letters and dropped the letters unique to Nubian. Next to try: a vision model told
  exactly which alphabet to expect, plus a pass that maps lookalikes back. Unverified in code.
- **The `canonical_words.json` matches need a human review** before anything calls them a gold set.
- **The learning app hasn't been started.** The `output/app/` datasets exist locally only.
- **4 books in `books/` haven't been extracted:**
  - Armbruster's *Dongolese Nubian: A Grammar*
  - Browne's *Introduction to Old Nubian*
  - Badr's *Read in Nubian*
  - Kabbara's *Nubian Language: How We Write It*

  The grammar and Old Nubian books matter most for the Nubian-script OCR work.
- **Done:** `pyproject.toml` lists the Python dependencies (`datalab-python-sdk`, `python-dotenv`,
  `pypdfium2`, and Pillow, which pypdfium2's `to_pil()` needs). Versions aren't pinned because no
  install recorded them.
- **Done:** merger moved to `corpus/merger.py`, prototype to `archive/prototype/`, a README in each
  folder. The rebuilt corpus matched HEAD apart from the `canonical_id` order, fixed below.
- **Fixed:** `canonical_id` used to change between runs, because tied gloss words came out in
  hash-seed order. Ties now break alphabetically. 154 of 279 IDs changed once; the output is now
  identical under any `PYTHONHASHSEED`.
- **Fixed:** the Armbruster column split is reproducible. The original script was never committed.
  `pipeline-api/armbruster_split_columns.py` re-cuts the pages from
  `armbruster_column_boxes.json`, the exact crop boxes recovered from the 615 original images. Its
  `--check` mode reports 615/615 matching pixel for pixel. Pages beyond 222 (the English–Nubian
  section) have no boxes yet.
- **Done:** API keys load through `pipeline-api/env.py` and `pipeline-llm/src/env.ts` from the
  repo-root `.env` or the shell, documented in `.env.example`. `pipeline-api/local.env` is no longer
  read; move its key into `.env`. Fresh-clone walkthrough: [getting-started.md](./getting-started.md).
- **`pipeline-llm/.gitignore` excludes `package-lock.json`**, so TypeScript installs aren't pinned.
  Tracking the lockfile would make LLM runs reproducible.
- **Removed:** the leftover untracked folders `pipeline-api/schemas/` and `pipeline-api/tests/`.
- **Done:** extraction output (JSON + OCR HTML, about 60 MB, 1,222 files) is tracked, so a fresh clone
  can rebuild the corpus. `output/manifest.json` no longer records this machine's path.
- **About 1.1 GB of page images (`*.png`) have no backup.** They can be re-rendered from the PDFs, which
  also have no backup. See [structure.md](./structure.md).
- **The blog drafts** (`blog-post.md`, `blog-post-personal.md`) are untracked on purpose.
