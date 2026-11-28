import json
import sys
import unittest
from copy import deepcopy
from pathlib import Path

from jsonschema import ValidationError

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from proverbs import OUTPUT, SCHEMA, SOURCE, export_dictionary, load_validator, validate_export


class ProverbExportTests(unittest.TestCase):
    def setUp(self):
        self.record = {'id': 'example', 'entry_type': 'proverb', 'headword': 'Á',
                       'proverb_transliteration': 'Á, é.', 'proverb_literal': 'A saying.'}

    def test_complete_text_and_absent_meaning(self):
        entry, = export_dictionary([self.record])['entries']
        self.assertEqual(entry['headword'], 'Á, é.')
        self.assertEqual(entry['senses'], [{'headwordTranslations': [{'langCode': 'en', 'text': 'A saying.'}]}])

    def test_duplicate_text_kept_but_duplicate_ids_rejected(self):
        self.assertEqual(len(export_dictionary([self.record, dict(self.record, id='other')])['entries']), 2)
        with self.assertRaisesRegex(ValueError, 'duplicate source ID'):
            export_dictionary([self.record, self.record])

    def test_schema_failure_is_distinct_from_fidelity_failure(self):
        expected = export_dictionary([self.record])
        validator = load_validator(SCHEMA)
        changed = deepcopy(expected)
        del changed['entries'][0]['headword']
        with self.assertRaises(ValidationError):
            validate_export(changed, expected, validator)
        changed['entries'][0]['headword'] = 'Wrong but schema-valid'
        with self.assertRaisesRegex(ValueError, 'example:'):
            validate_export(changed, expected, validator)

    @unittest.skipUnless(SOURCE.exists(), 'local parsed proverb collection not available')
    def test_actual_export_against_all_source_records(self):
        records = json.loads(SOURCE.read_text(encoding='utf-8'))['entries']
        document = json.loads(OUTPUT.read_text(encoding='utf-8'))
        load_validator(SCHEMA).validate(document)
        entries = {entry['id']: entry for entry in document['entries']}
        self.assertEqual(len(entries), 500)
        self.assertEqual([entry['id'] for entry in document['entries']], [row['id'] for row in records])
        for record in records:
            with self.subTest(id=record['id']):
                entry = entries[record['id']]
                self.assertEqual(entry['headword'], record['proverb_transliteration'])
                sense, = entry['senses']
                for original, exported in [('proverb_literal', 'headwordTranslations'),
                                           ('proverb_meaning', 'headwordExplanations')]:
                    if record.get(original):
                        self.assertEqual(sense[exported], [{'langCode': 'en', 'text': record[original]}])
                    else:
                        self.assertNotIn(exported, sense)
