"""Count non-proverb records that can map to a single-language dictionary."""

import json
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path


CORPUS = Path(__file__).resolve().parents[1] / 'output/corpus/unified_corpus.json'
LANGUAGES = {
    'D': 'Dongolawi', 'K': 'Kenzi', 'M': 'Nobiin', 'FM': 'Nobiin', 'F': 'Nobiin',
    'Mid': 'Midob', 'ON': 'Old Nubian',
}


def form_issues(entry):
    forms = entry.get('forms', [])
    issues = []
    languages = {LANGUAGES.get(form.get('dialect')) for form in forms}
    if not forms:
        issues.append('no forms')
    elif None in languages or len(languages) != 1:
        issues.append('multiple, grouped or unmapped languages')
    headword = entry.get('headword', '')
    if not headword.strip() or not any(form.get('romanization') == headword for form in forms):
        issues.append('headword does not match a recorded romanization')
    return issues


def contains_arabic_letter(text):
    return any('ARABIC LETTER' in unicodedata.name(char, '') for char in text)


def meaning_issues(entry):
    issues = []
    english = entry.get('english', [])
    if not english or not all(isinstance(text, str) and text.strip() for text in english):
        issues.append('missing English gloss')
    elif len(english) != 1:
        issues.append('multiple English glosses')
    arabic = entry.get('arabic', [])
    if arabic and not (len(arabic) == 1 and contains_arabic_letter(arabic[0])):
        raw = entry.get('raw_entry', {})
        script, roman = raw.get('arabic_script') or '', raw.get('arabic_translation') or ''
        if not (entry['source'] == 'murray' and len(arabic) == 2 and set(arabic) == {script, roman}
                and contains_arabic_letter(script) and not contains_arabic_letter(roman)):
            issues.append('Arabic alternatives or script need mapping')
    if entry.get('sudani_arabic'):
        issues.append('Sudani Arabic needs source-specific mapping')
    return issues


def summarize(entries):
    sources = defaultdict(Counter)
    reasons = Counter()
    seen = set()
    for entry in entries:
        if entry['entry_type'] == 'proverb':
            continue
        entry_id = entry['id']
        if not entry_id or entry_id in seen:
            raise ValueError(f'Missing or duplicate ID: {entry_id!r}')
        seen.add(entry_id)
        forms, meanings = form_issues(entry), meaning_issues(entry)
        if forms and meanings:
            bucket = 'both'
        elif forms:
            bucket = 'form only'
        elif meanings:
            bucket = 'meaning only'
        else:
            bucket = 'candidate'
        sources[entry['source']][bucket] += 1
        reasons.update(forms + meanings)
    return sources, reasons


if __name__ == '__main__':
    sources, reasons = summarize(json.loads(CORPUS.read_text(encoding='utf-8'))['entries'])
    print(f'{"source":14} {"candidate":>10} {"held":>8} {"form only":>10} {"meaning only":>13} {"both":>8}')
    for name, counts in [*sorted(sources.items()), ('TOTAL', sum(sources.values(), Counter()))]:
        forms, meanings, both = counts['form only'], counts['meaning only'], counts['both']
        print(f'{name:14} {counts["candidate"]:10} {forms+meanings+both:8} {forms:10} {meanings:13} {both:8}')
    print('\nIndividual reasons (a record can have more than one):')
    for reason, count in reasons.most_common():
        print(f'{count:6}  {reason}')
