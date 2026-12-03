"""지방 이름(PROV 키) 중 GFM이 바닐라 영어 이름을 바꿨는데 한글은 바닐라 그대로인 줄을 Opus로 판정.
같은 곳의 철자 차이면 지금 한글 유지, 다른 이름이면 GFM 영어를 새로 옮김.

사용:
  python3 tools/prov_names.py <제안.tsv>            # 판정 → 제안 파일 (저장소는 안 건드림)
  python3 tools/prov_names.py --apply <제안.tsv>    # 사용자 확인 후: 바뀐 줄만 저장소에 status `기계`로
"""
import csv
import glob
import os
import re
import sys

from loc import GFM, TM, first_read, read_tm, write_tm
from translate import call, english

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODEL = 'opus'
RULES = """You check Korean names of provinces in the Victoria II mod "Greater Flavor Mod".
Input: JSON {key: "vanilla: <old English name> | GFM: <current English name> | Korean: <current Korean name>"}.
The Korean name was made for the vanilla English name. The mod changed the English name.
For each key output a Korean name:
- If the GFM name is the same place under a spelling variant or transliteration of the same name (Luhansk/Lugansk, Agades/Agadez), output the current Korean name unchanged.
- Otherwise (a different name, e.g. Port Arthur -> Lushun, Abadan -> al-Muhammarah), output a Korean transliteration of the GFM name following standard Korean loanword rules (외래어 표기법), e.g. Lushun -> 뤼순.
Output only the name, no notes."""
FIELDS = ['key', 'file', 'vanilla_en', 'gfm_en', 'old_ko', 'new_ko']


def stale():
    loc = os.path.join(GFM, 'GFM', 'localisation')
    fr = first_read({n: open(os.path.join(loc, n), 'rb').read() for n in os.listdir(loc) if n.endswith('.csv')})
    gfm = {k: (n, english(v)) for (n, k), v in fr.items()}
    tm = {r['key']: r['ko'] for p in glob.glob(os.path.join(TM, 'localisation', '*.tsv')) for r in read_tm(p)}
    out = []
    with open(os.path.join(ROOT, 'glossary', 'vanilla.tsv'), encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t'):
            for k in r['keys'].split():
                if re.fullmatch(r'PROV\d+', k) and k in gfm and gfm[k][1].strip() != r['en'].strip() and tm.get(k) == r['ko']:
                    out.append({'key': k, 'file': gfm[k][0], 'vanilla_en': r['en'], 'gfm_en': gfm[k][1], 'old_ko': r['ko']})
    return out


def apply(path):
    with open(path, encoding='utf-8', newline='') as f:
        rows = [r for r in csv.DictReader(f, delimiter='\t') if r['new_ko'] != r['old_ko']]
    by_file = {}
    for r in rows:
        by_file.setdefault(r['file'], {})[r['key']] = r['new_ko']
    for name, new in by_file.items():
        p = os.path.join(TM, 'localisation', name[:-4] + '.tsv')
        tm = read_tm(p)
        for t in tm:
            if t['key'] in new:
                t.update(ko=new.pop(t['key']), status='기계', source=f'claude-{MODEL}')
        assert not new, f'저장소에 없는 키: {new}'
        write_tm(p, tm)
    print(f'저장소 반영 {len(rows)}줄')


def main(out):
    rows = stale()
    print(f'대상 {len(rows)}곳')
    for i in range(0, len(rows), 100):
        part = rows[i:i + 100]
        ko, u = call(MODEL, {r['key']: f"vanilla: {r['vanilla_en']} | GFM: {r['gfm_en']} | Korean: {r['old_ko']}" for r in part}, [], RULES)
        for r in part:
            r['new_ko'] = ko.get(r['key'], r['old_ko']).strip()
        print(f'  {i + len(part)}/{len(rows)} {u}')
    with open(out, 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, FIELDS, delimiter='\t', lineterminator='\n')
        w.writeheader()
        w.writerows(rows)
    print(f'바뀜 {sum(r["new_ko"] != r["old_ko"] for r in rows)} / {len(rows)} → {out}')


if __name__ == '__main__':
    if sys.argv[1] == '--apply':
        apply(sys.argv[2])
    else:
        main(sys.argv[1])
