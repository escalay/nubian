# corpus

`merger.py` reads what each book pipeline wrote under `output/<book>/` and builds one corpus from
it. It calls no API and needs only the Python standard library.

```mermaid
flowchart LR
  books["output/&lt;book&gt;/<br/>parsed + LLM JSON"] --> merge["merge"]
  merge --> unified["output/corpus/<br/>unified_corpus.json"]
  unified --> canonical["canonical"] --> cw["output/corpus/<br/>canonical_words.json"]
  unified --> appds["app-datasets"] --> app["output/app/*.json"]
  conv["source-conventions"] --> sc["output/corpus/<br/>source_conventions/"]
```

## Run it

From the repo root:

```bash
python3 corpus/merger.py all
```

Or one step at a time:

| Step | What it does | Writes |
|---|---|---|
| `refresh-murray` | Joins Murray's per-page LLM files into one | `output/murray/llm-canonical/murray_canonical.json` |
| `source-conventions` | Writes what each book's codes and signs mean | `output/corpus/source_conventions/*.json` |
| `manifest` | Counts what each book pipeline produced | `output/manifest.json` |
| `qa` | Checks the book outputs for problems | `output/qa_report.json` |
| `merge` | Normalizes every book into source records | `output/corpus/unified_corpus.json` |
| `canonical` | Proposes matches of the same word across books | `output/corpus/canonical_words.json` |
| `app-datasets` | Builds flashcards, a search index, dialect comparison and proverb sentences | `output/app/*.json` |
| `source-sampling` | Picks 5 sample entries per book for spot checks | `output/corpus/source_sampling_report.json` |

## What it guarantees

- **No source record is dropped.** Every book entry keeps its ID, book and page. Matching links
  records; it never replaces them ([ADR 0004](../docs/adr/0004-merge-without-losing-source-records.md)).
- **Shared dialect codes are expanded.** Murray's KD, KM, DM and KDM become one form per variety,
  marked `attestation_scope: shared`, with the original code kept.
- **Murray's printed forms win.** Each LLM canonical entry is paired with the plain LLM read so the
  book's own forms and English take priority over enriched ones.
- **Matching is conservative.** A cross-book match needs two or more books and overlapping English.
  Unclear groups go to `needs_review` or `rejected_candidates` instead of being merged.

## Known issue

The `canonical_id` values change from run to run: the words that make up an ID come out in a
different order depending on Python's hash seed. The matches themselves are stable. Fixing this needs
a sorted word order in `canonical_id_for`. Until then, don't store canonical IDs elsewhere.

## Before you commit

A regenerated `unified_corpus.json` can be a diff of 100k+ lines. Commit it together with the
merger change that caused it, and never hand-edit the JSON.
