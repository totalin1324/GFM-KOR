"""지방 이름(PROV 키) 중 GFM이 바닐라 영어 이름을 바꿨는데 한글은 바닐라 그대로인 줄을 Opus로 판정.
같은 곳의 철자 차이면 지금 한글 유지, 다른 이름이면 GFM 영어를 새로 옮김.
주 이름(`--states`, ABC_123 키)은 바닐라 한글부터 영어와 다른 이름이 있어(Bayern→오버바이에른) 전부를 지금 영어와 맞대어 판정.

사용:
  python3 tools/prov_names.py [--states|--all] <제안.tsv>  # --all: 지방 전체에서 다른 이름이 들어간 줄만  # 판정 → 제안 파일 (저장소는 안 건드림)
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
# 원칙 (2026-12-05 사용자 결정): 현지어 이름은 그대로 옮김, 당시 이름을 따름, 여러 낱말 외국 이름은 붙여 씀, Upper/Lower는 상부/하부
RULES_STATES = """You check Korean names of states (groups of provinces) in the Victoria II mod "Greater Flavor Mod".
Input: JSON {key: "GFM: <current English name> | Korean: <current Korean name>"}. The Korean names come from older translations and may not fit the current English.
The mod deliberately uses the local or period name (the language of the 1836 ruler, the name used at the time). The Korean must follow the English name as given.
For each key output a Korean name:
- Keep the current Korean only if it renders the same name in the same language (a spelling variant or transliteration, e.g. Agades/Agadez, Moskva/모스크바).
- Otherwise output a Korean transliteration of the English name following standard Korean loanword rules (외래어 표기법), from the language the name is in. This includes:
  - a local-language name where the Korean uses the familiar exonym: Halab -> 할라브 (not 알레포), Kibris -> 크브르스 (not 키프로스), Böhmen -> 뵈멘 (not 보헤미아), Kuzey Makedonya -> 쿠제이마케도니아
  - a period name where the Korean uses the modern name: Ceylon -> 실론 (not 스리랑카), Dahomey -> 다호메이 (not 베냉), Formosa -> 포르모사 (not 대만)
  - a different place or extra/missing direction words: Bayern -> 바이에른 (not 오버바이에른), Kong -> 콩 (not 동코트디부아르)
- Write a foreign name of several words without spaces: Chaco Boreal -> 차코보레알, Iraq-e Ajami-ye Shomali -> 이라케아자미예쇼말리. A Korean generic word stays spaced: 솔로몬 제도, 노던 준주.
- English direction words become a prefix: West Borneo -> 서보르네오. Upper/Lower become 상부/하부: Upper Guinea -> 상부 기니, Lower Elbe -> 하부 엘베.
- Chinese, Korean and Japanese names: the Korean reading convention of the current Korean is fine (Shantung -> 산동, Chihli -> 직예); keep it when it is the same name.
Output only the name, no notes."""
# 지방 전체 검사(세션 16 사용자 결정): 디시 번역에 다른 이름이 들어간 것만 고침(Sochi→세고제로호). 익숙한 한국어 이름·철자 차이는 그대로
RULES_WRONG = """You check Korean names of provinces in the Victoria II mod "Greater Flavor Mod".
Input: JSON {key: "GFM: <current English name> | Korean: <current Korean name>"}. The Korean names come from an older translation that sometimes put a wrong name on a line.
For each key output a Korean name:
- Keep the current Korean when it names the same place: a transliteration, a spelling variant, an older or newer name of the same place, or the familiar Korean name (Halab/알레포, Wien/빈, Agades/아가데즈). When in doubt, keep it.
- Replace it only when it is clearly a different place or name (Sochi/세고제로호), garbled, or not Korean. Then output a Korean transliteration of the English name following standard Korean loanword rules (외래어 표기법), from the language the name is in, written without spaces between words of a foreign name.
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


def all_states(pattern=r'[A-Z][A-Z0-9]{2}_\d+'):
    loc = os.path.join(GFM, 'GFM', 'localisation')
    fr = first_read({n: open(os.path.join(loc, n), 'rb').read() for n in os.listdir(loc) if n.endswith('.csv')})
    tm = {(os.path.basename(p)[:-4] + '.csv', r['key']): r['ko'] for p in glob.glob(os.path.join(TM, 'localisation', '*.tsv')) for r in read_tm(p)}
    return [{'key': k, 'file': n, 'vanilla_en': '', 'gfm_en': english(v).strip(), 'old_ko': tm[(n, k)]}
            for (n, k), v in sorted(fr.items(), key=lambda x: x[0][1]) if re.fullmatch(pattern, k) and (n, k) in tm]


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


def main(out, states, wrong=False):
    rows = all_states(r'PROV\d+') if wrong else all_states() if states else stale()
    print(f'대상 {len(rows)}곳')
    for i in range(0, len(rows), 100):
        part = rows[i:i + 100]
        ko, u = call(MODEL, {r['key']: (f"vanilla: {r['vanilla_en']} | " if not (states or wrong) else '') + f"GFM: {r['gfm_en']} | Korean: {r['old_ko']}"
                             for r in part}, [], RULES_WRONG if wrong else RULES_STATES if states else RULES)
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
    elif sys.argv[1] == '--states':
        main(sys.argv[2], True)
    elif sys.argv[1] == '--all':
        main(sys.argv[2], False, True)
    else:
        main(sys.argv[1], False)
