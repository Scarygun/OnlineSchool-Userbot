"""Independent bot catalogue; website_content.json is a local content snapshot."""
import json
from pathlib import Path
CONTENT = json.loads(Path(__file__).with_name('website_content.json').read_text())
SUBJECTS = ['math', 'lang', 'bio', 'chem', 'phys', 'hist', 'geo']
LANGUAGES = ['eng', 'rus', 'jap', 'kor']
YOUTH = [x + '-12plus' for x in ['rus', 'eng', 'jap', 'kor']]
ALL = SUBJECTS + LANGUAGES + YOUTH
CERTIFICATES = {'eng': ['eng_ielts', 'eng_national'], 'rus': ['rus_trki'], 'jap': ['jap_jlpt'], 'kor': ['kor_topik1', 'kor_topik2']}

def group(course):
    return 'youth' if course in YOUTH else 'languages' if course in LANGUAGES else 'national'

def name(course, lang='uz'):
    base = course.split('-')[0]
    key = base + '_title' if base in LANGUAGES else 'cert_' + base
    result = CONTENT[lang]['courses'][key]
    if course in YOUTH:
        result += ' — ' + CONTENT[lang]['courses']['tab_youth']
    return result

def price(course, lang='uz'):
    amount = {'national': '299 000', 'languages': '329 000', 'youth': '229 000'}[group(course)]
    return CONTENT[lang]['courses']['price_from'].replace('{{price}}', amount)

def description(course, lang='uz'):
    text = CONTENT[lang]['courses']
    lines = [name(course, lang), '', text['youth_desc' if course in YOUTH else 'cert_desc']]
    if course in LANGUAGES:
        lines += [text[key] for key in CERTIFICATES[course]]
    return '\n'.join(lines + ['', price(course, lang)])
