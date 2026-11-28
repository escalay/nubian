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
  folder. The rebuilt corpus matched HEAD except for the `canonical_id` issue below.
- **`canonical_id` changes between runs.** The gloss words in an ID come out in a different order
  depending on Python's hash seed (checked with `PYTHONHASHSEED=1` vs `2`). The matches are stable;
  only the IDs move. Fix by sorting the words in `canonical_id_for` (`corpus/merger.py`).
- **The Armbruster column-split script isn't tracked.** Only its 615 images exist in
  `output/armbruster/columns/`.
- **Leftover empty folders** `pipeline-api/schemas/` and `pipeline-api/tests/` (untracked) can be deleted.
- **About 1.2 GB of local stage output has no backup.** See [structure.md](./structure.md).
- **The blog drafts** (`blog-post.md`, `blog-post-personal.md`) are untracked on purpose.
