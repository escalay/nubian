import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from readiness import form_issues, meaning_issues, summarize


class ReadinessTests(unittest.TestCase):
    def setUp(self):
        self.entry = {'source': 'murray', 'entry_type': 'word', 'id': 'one', 'headword': 'áru',
                      'forms': [{'dialect': 'D', 'romanization': 'áru'}], 'english': ['rain']}

    def test_headword_and_language_are_independent_checks(self):
        for dialect in ['KD', 'unmapped']:
            entry = dict(self.entry, forms=[{'dialect': dialect, 'romanization': 'other'}])
            self.assertEqual(len(form_issues(entry)), 2)
        self.assertTrue(form_issues(dict(self.entry, forms=self.entry['forms'] + [{'dialect': 'M'}])))
        self.assertFalse(form_issues(self.entry))

    def test_only_explicit_murray_script_pair_is_accepted(self):
        entry = dict(self.entry, arabic=['maṭar', 'مطر'],
                     raw_entry={'arabic_script': 'مطر', 'arabic_translation': 'maṭar'})
        self.assertFalse(meaning_issues(entry))
        self.assertTrue(meaning_issues(dict(entry, source='sambaj')))
        self.assertTrue(meaning_issues(dict(entry, raw_entry={})))
        self.assertTrue(meaning_issues(dict(entry, arabic=['مطر', 'غيث'])))

    def test_counts_are_exclusive_and_proverbs_are_excluded(self):
        records = [self.entry, dict(self.entry, id='two', forms=[]),
                   dict(self.entry, id='three', english=['rain', 'shower']),
                   dict(self.entry, id='four', forms=[], english=[]), {'entry_type': 'proverb'}]
        counts, reasons = summarize(records)
        self.assertEqual(counts['murray'], {'candidate': 1, 'form only': 1, 'meaning only': 1, 'both': 1})
        self.assertEqual(reasons['no forms'], 2)

    def test_duplicate_non_proverb_id_fails_the_count(self):
        with self.assertRaisesRegex(ValueError, 'duplicate ID'):
            summarize([self.entry, self.entry])
