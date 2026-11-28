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
- **No Python dependency manifest.** Only `dmlex/` pins its dependency. Rebuilding the pipelines on
  a new machine means reading the imports: `datalab_sdk`, `python-dotenv`, `pypdfium2`. The README's
  Tech Stack lists NumPy and Pillow, but no tracked Python file imports them.
- **About 1.2 GB of local stage output has no backup.** See [structure.md](./structure.md).
- **The blog drafts** (`blog-post.md`, `blog-post-personal.md`) are untracked on purpose.
