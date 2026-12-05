"""나라 이름(TAG, TAG_정부형태)·형용사(_ADJ)·정당 이름(TAG_이념)을 지금 GFM 영어와 맞대어 Opus로 판정.
같은 영어는 한 번만 판정해 모든 키에 같은 한글을 쓴다(디시 번역이 정당 이름을 나라마다 다르게 옮긴 문제: Communist Party→"가자 인민 공화국").

사용:
  python3 tools/country_names.py <제안.tsv>            # 판정 → 제안 파일 (저장소는 안 건드림)
  python3 tools/country_names.py --apply <제안.tsv>    # 사용자 확인 후: 바뀐 키만 저장소에 status `기계`로 (`검수` 줄은 건드리지 않음)
"""
import collections
import csv
import glob
import os
import re
import sys

from loc import GFM, TM, first_read, read_tm, write_tm
from translate import call, english

MODEL = 'opus'
PARTY = set('conservative reactionary liberal communist fascist radical socialist anarcho_liberal social_liberal '
            'prov_gov_conservative prov_gov_liberal'.split())
COMMON = """The Korean comes from older translations and may not fit the current English.
Input: JSON {id: "<English> | <current Korean>"}; several current Korean variants are separated by " / ".
For each id output ONE Korean name, used for every occurrence of that English:
- If one of the current variants correctly renders the English, output that variant.
- Otherwise translate the English as given. Do not add words the English does not have (English Modena-Reggio is 모데나-레조, not 모데나 공국) and do not drop words it has.
- Proper names: established Korean name of the place if it is the same name (France -> 프랑스); otherwise transliterate from the language the name is in, following 외래어 표기법 (local and period names stay as given: Ceylon -> 실론). A foreign name of several words is written without spaces; a hyphen between two names stays (모데나-레조).
Output only the name, no notes."""
RULES = {
    '나라': 'You check Korean country names (per government type) in the Victoria II mod "Greater Flavor Mod".\n' + COMMON +
          '\n- Translate descriptive words: Kingdom of X -> X 왕국, Republic -> 공화국, Empire -> 제국, Duchy -> 공국.',
    '형용사': 'You check Korean country adjectives in the Victoria II mod "Greater Flavor Mod". The game shows them before a '
           'noun, e.g. "<adjective> 영토". Convention: the Korean country name + 령 (French -> 프랑스령, Modenian -> 모데나령).\n' + COMMON,
    '정당': 'You check Korean political party names in the Victoria II mod "Greater Flavor Mod".\n' + COMMON +
          '\n- Party names are translated by meaning in Korean party style: Communist Party -> 공산당, Reform Faction -> 개혁파, '
          'Radicali -> 급진당, Moderati -> 온건당. Never put a country name into a party name unless the English has it.',
}
FIELDS = ['kind', 'en', 'keys', 'old_ko', 'new_ko']


def kind_of(suffix):
    if suffix in PARTY:
        return '정당'
    return '형용사' if suffix.endswith('ADJ') else '나라'


def groups():
    loc = os.path.join(GFM, 'GFM', 'localisation')
    fr = first_read({n: open(os.path.join(loc, n), 'rb').read() for n in os.listdir(loc) if n.endswith('.csv')})
    tm = {(os.path.basename(p)[:-4] + '.csv', r['key']): r['ko'] for p in glob.glob(os.path.join(TM, 'localisation', '*.tsv'))
          for r in read_tm(p)}
    g = collections.defaultdict(list)
    for (n, k), v in sorted(fr.items()):
        m = re.fullmatch(r'[A-Z][A-Z0-9]{2}(?:_([A-Za-z_]+))?', k)
        if not m or (m.group(1) or '').endswith('desc') or (n, k) not in tm:
            continue
        g[(kind_of(m.group(1) or ''), english(v).strip())].append((n, k, tm[(n, k)]))
    return [{'kind': kd, 'en': en, 'keys': '|'.join(f'{n}:{k}' for n, k, _ in ks),
             'old_ko': ' / '.join(sorted({ko for _, _, ko in ks}))} for (kd, en), ks in g.items()]


def main(out):
    rows = groups()
    for kd in RULES:
        part_all = [r for r in rows if r['kind'] == kd]
        print(f'{kd} {len(part_all)}종')
        for i in range(0, len(part_all), 100):
            part = part_all[i:i + 100]
            ko, u = call(MODEL, {f'n{j}': f"{r['en']} | {r['old_ko']}" for j, r in enumerate(part)}, [], RULES[kd])
            for j, r in enumerate(part):
                r['new_ko'] = ko.get(f'n{j}', '').strip()
            print(f'  {i + len(part)}/{len(part_all)} {u}')
    missing = [r['en'] for r in rows if not r['new_ko']]
    with open(out, 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, FIELDS, delimiter='\t', lineterminator='\n')
        w.writeheader()
        w.writerows(rows)
    print(f'바뀜 {sum(r["new_ko"] != r["old_ko"] for r in rows)} / {len(rows)}, 응답 누락 {len(missing)} → {out}')


def apply(path):
    with open(path, encoding='utf-8', newline='') as f:
        rows = [r for r in csv.DictReader(f, delimiter='\t') if r['new_ko']]
    by_file = collections.defaultdict(dict)
    for r in rows:
        for fk in r['keys'].split('|'):  # 파일 이름에 빈칸 있음
            n, k = fk.split(':', 1)
            by_file[n][k] = r['new_ko']
    changed, kept = 0, 0
    for name, new in by_file.items():
        p = os.path.join(TM, 'localisation', name[:-4] + '.tsv')
        tm = read_tm(p)
        for t in tm:
            ko = new.pop(t['key'], None)
            if ko is None or ko == t['ko']:
                continue
            if t['status'] == '검수':
                kept += 1
                continue
            t.update(ko=ko, status='기계', source=f'claude-{MODEL}')
            changed += 1
        assert not new, f'저장소에 없는 키: {list(new)[:5]}'
        write_tm(p, tm)
    print(f'저장소 반영 {changed}줄, 검수 줄이라 건너뜀 {kept}줄')


if __name__ == '__main__':
    if sys.argv[1] == '--apply':
        apply(sys.argv[2])
    else:
        main(sys.argv[1])
