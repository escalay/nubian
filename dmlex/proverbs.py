# /// script
# requires-python = ">=3.10"
# dependencies = ["jsonschema==4.26.0"]
# ///
"""Export the parsed Habbob proverbs as a DMLex 1.0 dictionary."""

import argparse
import hashlib
import json
from pathlib import Path
from tempfile import NamedTemporaryFile

from jsonschema import Draft202012Validator, ValidationError


PIPELINE = Path(__file__).resolve().parent
PROVERBS = PIPELINE.parent / 'output' / 'proverbs'
SOURCE = PROVERBS / 'proverbs_parsed.json'
OUTPUT = PROVERBS / 'proverbs_dmlex.json'
SCHEMA = PIPELINE / 'schemas' / 'dmlex-1.0.schema.json'
SCHEMA_SHA256 = '700af3115b99fcf5910cbfeb231acb290d33a4931ea55c3356cd781cca0af86e'


def export_dictionary(records):
    entries = []
    seen = set()
    for record in records:
        entry_id = record['id']
        if not entry_id or entry_id in seen:
            raise ValueError(f'Missing or duplicate source ID: {entry_id!r}')
        seen.add(entry_id)
        if record['entry_type'] != 'proverb' or not record.get('proverb_transliteration'):
            raise ValueError(f'{entry_id}: expected a proverb with a full transliteration')
        sense = {}
        for source, target in [('proverb_literal', 'headwordTranslations'),
                               ('proverb_meaning', 'headwordExplanations')]:
            text = record.get(source)
            if text is not None and not isinstance(text, str):
                raise ValueError(f'{entry_id}: expected text in {source}')
            if text:
                sense[target] = [{'langCode': 'en', 'text': text}]
        entries.append({'id': entry_id, 'headword': record['proverb_transliteration'],
                        'labels': ['proverb'], 'senses': [sense]})
    return {'title': 'Nubian Proverbs (Fadijja/Mahas)', 'langCode': 'fia',
            'translationLanguages': ['en'], 'entries': entries}


def load_validator(schema_path):
    raw = schema_path.read_bytes()
    if hashlib.sha256(raw).hexdigest() != SCHEMA_SHA256:
        raise ValueError('Schema checksum does not match the official DMLex 1.0 schema')
    schema = json.loads(raw)
    Draft202012Validator.check_schema(schema)
    return Draft202012Validator(schema)


def validate_export(document, expected, validator):
    validator.validate(document)
    if document == expected:
        return
    if document.get('entries') != expected['entries']:
        actual = document.get('entries', [])
        if len(actual) != len(expected['entries']):
            raise ValueError(f'Entry count differs: expected {len(expected["entries"])}, got {len(actual)}')
        for entry, source in zip(actual, expected['entries']):
            if entry != source:
                raise ValueError(f'{source["id"]}: exported entry or source order differs')
    raise ValueError('Dictionary metadata differs from expected export')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true', help='Validate the existing export without writing')
    parser.add_argument('--schema', type=Path, default=SCHEMA, help='Local copy of the official schema')
    args = parser.parse_args()
    try:
        records = json.loads(SOURCE.read_text(encoding='utf-8'))['entries']
        if len(records) != 500:
            raise ValueError(f'Expected 500 Habbob proverbs, found {len(records)}')
        expected = export_dictionary(records)
        validator = load_validator(args.schema)
        if args.check:
            validate_export(json.loads(OUTPUT.read_text(encoding='utf-8')), expected, validator)
        else:
            with NamedTemporaryFile(dir=OUTPUT.parent, mode='w+', encoding='utf-8', delete=False) as stage:
                staged_path = Path(stage.name)
                try:
                    json.dump(expected, stage, ensure_ascii=False, indent=2)
                    stage.write('\n')
                    stage.seek(0)
                    validate_export(json.load(stage), expected, validator)
                    stage.flush()
                    staged_path.replace(OUTPUT)
                finally:
                    staged_path.unlink(missing_ok=True)
        print(f'{OUTPUT}: {len(records)} proverbs; schema and source comparison passed')
        for field in ('proverb_literal', 'proverb_meaning'):
            missing = [record['id'] for record in records if not record.get(field)]
            print(f'{field}: {len(records) - len(missing)}/{len(records)}; missing: {", ".join(missing) or "none"}')
    except (ValueError, KeyError, OSError, ValidationError) as error:
        parser.exit(1, f'Export failed: {error}\n')


if __name__ == '__main__':
    main()
