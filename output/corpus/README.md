# output/corpus

The merged corpus. This is the only part of `output/` tracked in git. Every file here is generated
by [`corpus/merger.py`](../../corpus/README.md); change the merger and regenerate rather than
editing these files by hand.

| File | What it holds | Use it for |
|---|---|---|
| `unified_corpus.json` | All 14,140 source records from the five books (13,578 words, 500 proverbs, 33 phrases, 29 greetings), plus 1,263 cross-reference clusters | The full dataset. Each record keeps its book, page and source ID |
| `canonical_words.json` | 279 proposed matches of the same word across books, built from 639 records. Also 297 groups that need review and 141 rejected ones | Linking entries across books, and choosing words for human review. **Not a reviewed gold set** |
| `source_conventions/` | What each book's dialect codes and signs mean: `language_varieties.json`, `murray_dictionary_conventions.json`, `armbruster_lexicon_conventions.json` | Reading codes like KDM or signs like ˘ correctly |
| `source_sampling_report.json` | 5 sample entries per book, with page and screenshot path | Spot-checking extraction against the page images |

## One record

Each entry in `unified_corpus.json` has an `id` such as `armbruster_19_43`, the `source` book, the
`headword`, `forms` per variety, `english` meanings, optional Arabic, examples and etymology, and
`sources` with the page number. A matching DMLex export exists only for the proverbs so far; see
[`dmlex/`](../../dmlex/README.md).

Counts checked 2026-11-28.
