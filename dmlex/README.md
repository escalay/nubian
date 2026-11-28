# Nubian dictionaries in DMLex

The 500 Habbob proverbs are the only entries exported to DMLex so far. For the other four books we can count which records fit a conservative mapping, but there is no word exporter yet. To pick up the work, run `python3 dmlex/readiness.py` from the repo root. It reads the corpus without writing anything.

## Which JSON do I want?

| File (relative to the repo root) | Use it for |
|---|---|
| `output/corpus/unified_corpus.json` | All five books: 14,140 source records, including the 500 proverbs. For a future word export, start here and keep each record's ID. |
| `output/corpus/canonical_words.json` | Proposed matches *between* books: 279 groups built from 639 source records. The matcher labels 220 confirmed and 59 probable. This is neither the full dictionary nor a human-reviewed gold set. |
| `output/proverbs/proverbs_parsed.json` | Source for the proverb export. Look up an ID here for the original script, transliteration and book page. This file is local, not tracked by Git. |
| `output/proverbs/proverbs_dmlex.json` | Generated Nobiin–English dictionary. Also local. Its 500 entries are the same proverbs counted in the unified corpus. |

## How a proverb becomes a dictionary entry

1. The [book parser](../pipeline-api/proverbs_pipeline.py) separates the original script, transliteration, literal English translation and intended meaning. The [corpus merger](../pipeline-api/unified_corpus_merger.py) combines records from all books; its `build_canonical_words` step looks for word matches using normalized spelling and English gloss overlap. **Neither merging nor matching is required to export proverbs.**
2. [`export_dictionary` in `proverbs.py`](proverbs.py) reads each parsed record and keeps its ID. The headword is the *full transliteration*: the parser’s shorter lookup headword can stop at the first comma. The literal English goes in `headwordTranslations`; the intended meaning goes in `headwordExplanations`. For “Even a billy goat has a beard,” this keeps the wording separate from the lesson about judging by appearance.
3. Before replacing the local export, `load_validator` checks the [vendored schema](schemas/dmlex-1.0.schema.json) against the pinned checksum of the [OASIS DMLex 1.0 JSON Schema](https://docs.oasis-open.org/lexidma/dmlex/v1.0/os/schemas/JSON/dmlex.schema.json). `validate_export` checks the document structure and compares the serialized result with the expected entries, including order. The [proverb tests](tests/test_proverbs.py) also compare the saved translations and explanations directly with their source records. None of these checks verifies the OCR against a book page.

## Run from the repo root

```bash
python3 dmlex/readiness.py             # count non-proverb candidates; no output file
uv run dmlex/proverbs.py               # generate and validate the local proverb dictionary
uv run dmlex/proverbs.py --check       # validate the existing file without rewriting it
uv run --no-project --with jsonschema==4.26.0 python -m unittest discover -s dmlex/tests
```

Readiness uses only Python and the tracked unified corpus. The proverb commands need the local parsed collection and Python 3.10+; `uv` supplies the pinned validator dependency. If the parsed file is absent, the full-corpus proverb test skips. If it is present, generate the export before running the tests. No command here runs OCR or requires an API key.

## Progress and remaining decisions

Checked against the working corpus on **2026-11-28**. The proverb export passed schema validation: 500 unique IDs, 500 literal translations, 499 separate explanations. Record `proverbs_73_199` has its explanation attached to its literal text in the parsed source. The exporter preserves that text rather than silently editing it.

| Non-proverb source | Candidates | Held |
|---|---:|---:|
| Armbruster | 4,675 | 3,543 |
| Murray | 740 | 2,777 |
| Sambaj | 42 | 1,622 |
| Satzinger | 0 | 241 |
| **Total** | **5,457** | **8,183** |

[`readiness.py`](readiness.py) counts a candidate when the headword matches a recorded romanization exactly, the forms map to one language in its explicit code list, and there is one nonempty English gloss. Arabic may be absent, a single value containing an Arabic letter, or a Murray script/romanization pair supported by the raw fields. Sudani Arabic needs a separate mapping. A pass means the fields fit these rules, not that someone has checked the translation. A hold does not mean the record is unusable.

Of the held records, 2,007 need only a language or headword rule, 4,210 need only a meaning or translation rule, and 1,966 need both. For example, `satzinger_8_3` has the English lookup headword “Good morning” and the Nobiin form `maska fiónàà`; using its lookup headword as Nubian would be wrong. Likewise, Armbruster’s `táriá?` has the English array `["shall", "I come?"]`. Treating each element as a separate meaning would split a question in two.

**Next unfinished step:** export candidates into separate language dictionaries and emit the held source IDs with their reasons. Validate every dictionary against the official schema and account for all 13,640 non-proverb IDs before calling the corpus export complete.
