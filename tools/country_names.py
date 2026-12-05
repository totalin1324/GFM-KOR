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
# 게임이 실제로 찾는 키만: 나라 = TAG·TAG_<정부형태>, 형용사 = TAG_ADJ·TAG_<정부형태>_ADJ, 정당 = 나라 파일의 party name.
# 키 모양으로만 고르면 디시전 제목·화면 문구(MON_claim_skadar_title, ..._EFF_TECH)가 섞이고 정당 _2 같은 키는 빠짐(세션 12)
GOV = set(re.findall(r'^(\w+)\s*=\s*\{', open(os.path.join(GFM, 'GFM', 'common', 'governments.txt'), encoding='latin1').read(), re.M)) \
    | {'dominion'}  # shortcut: 정부형태엔 없지만 이름 키가 65개 있어 포함, 게임이 쓰는지 미확인
TAGS = set(re.findall(r'^([A-Z][A-Z0-9]{2})\s*=', open(os.path.join(GFM, 'GFM', 'common', 'countries.txt'), encoding='latin1').read(), re.M))
PARTIES = {k for p in glob.glob(os.path.join(GFM, 'GFM', 'common', 'countries', '*.txt'))
           for k in re.findall(r'name\s*=\s*"?([A-Za-z0-9_]+)', open(p, encoding='latin1').read())}
COMMON = """The Korean comes from older translations and may not fit the current English.
Input: JSON {id: "<English> | <current Korean>"}; several current Korean variants are separated by " / ".
For each id output ONE Korean name, used for every occurrence of that English:
- If one of the current variants correctly renders the English, output that variant.
- Otherwise translate the English as given. Do not add words the English does not have (English Modena-Reggio is 모데나-레조, not 모데나 공국) and do not drop words it has.
- Proper names: established Korean name of the place if it is the same name (France -> 프랑스); otherwise transliterate from the language the name is in, following 외래어 표기법 (local and period names stay as given: Ceylon -> 실론). A foreign name of several words is written without spaces; a hyphen between two names stays (모데나-레조).
- Ivory Coast is 상아 해안, also when the English gives the French name (Cote d'Ivoire -> 상아 해안).
- A local-language or period name keeps its own spelling, never the modern or English exonym: Persiya -> 페르시야 (not 페르시아), Cipro -> 치프로 (not 키프로스), Serra Leoa -> 세하레오아 (not 시에라리온), Mähren -> 메렌 (not 모라비아), Turkey -> 터키 (not 튀르키예).
- Chinese names use the Korean reading of the characters: Sichuan -> 사천, Guizhou -> 귀주, Yunnan -> 운남, Henan -> 하남, Aomen -> 오문. Japanese names use the Japanese sound: Takeda -> 다케다, Seizogoku -> 세이조코쿠 (not 티베트국), Shinsairan -> 신사이란 (not 뉴질랜드).
Output only the name, no notes."""
RULES = {
    '나라': 'You check Korean country names (per government type) in the Victoria II mod "Greater Flavor Mod".\n' + COMMON +
          '\n- Translate descriptive words, in any language, and transliterate only the name: Kingdom of X -> X 왕국, Republic -> 공화국, '
          'Großherzogtum Posen -> 포젠 대공국, Sozialistische Weltrepublik -> 사회주의 세계 공화국, Schutzgebiet Kanada -> 캐나다 보호령, '
          'Governorato del Montenegro -> 몬테네그로 총독부, Knyazhyestvo Makyedoniya -> 마케도니야 공국.',
    '형용사': 'You check Korean country adjectives in the Victoria II mod "Greater Flavor Mod". The game shows them before a '
           'noun, e.g. "<adjective> 영토". Convention: the Korean country name + 령 (French -> 프랑스령, Modenian -> 모데나령).\n' + COMMON,
    # 원칙 (2026-12-06 사용자 결정): 보통 낱말은 뜻, 고유명사는 소리 / Faction·복수형은 ~주의파 / 약어는 영문 + (풀이)
    '정당': 'You check Korean political party names in the Victoria II mod "Greater Flavor Mod".\n' + COMMON +
          '\n- Translate the ordinary words of a party name by meaning, in any language: Partido Liberal -> 자유당, '
          'Radicali -> 급진당, Xorazm Kommunistlar -> 호라즘 공산당, Buxoro Kommunistlar -> 부하라 공산당, '
          'Toputanga-a-iwi -> 인민연합, Nighthawk Society -> 쏙독새 협회, Thunderbird Society -> 천둥새 협회. '
          'Historical terms with an established Korean term use it: Optimates -> 벌족파, Populares -> 민중파.'
          '\n- Transliterate only proper names: people, dynasties, places, and names of particular movements that are not '
          'ordinary words (Kingitanga -> 킹이탕가, Verdinaso -> 베르디나소, Fano -> 파노). Places inside a name stay places: '
          'Partido Fascista Argentino -> 아르헨티나 파시스트당.'
          '\n- English Faction and plural group names become ~파, with ~주의파 for an -ism: Communist Faction, The Communist Faction, '
          'Communists and The Communists -> 공산주의파; Liberal Faction, The Liberals -> 자유주의파; The Nationalists -> 민족주의파; '
          'Reform Faction, Reformers -> 개혁파; Sultan\'s Faction -> 술탄파. Never 파벌, never ~자들. '
          'Names with Party/Partei/Partido etc. stay ~당: Communist Party -> 공산당.'
          '\n- An acronym stays in Latin letters, followed by the Korean expansion in parentheses only if you know what it stands for: '
          'MPLA -> MPLA (앙골라 해방 인민 운동), ZANU -> ZANU (짐바브웨 아프리카 민족 연합). If you are not sure, output the acronym alone (UNDD -> UNDD).'
          '\n- Never put a country name into a party name unless the English has it.',
}
FIELDS = ['kind', 'en', 'keys', 'old_ko', 'new_ko']


def kind_of(key):
    if key in PARTIES:
        return '정당'
    suffix = key[4:]
    if suffix in GOV or not suffix and key in TAGS:
        return '나라'
    if suffix == 'ADJ' or suffix.endswith('_ADJ') and suffix[:-4] in GOV:
        return '형용사'
    return None


def groups():
    loc = os.path.join(GFM, 'GFM', 'localisation')
    fr = first_read({n: open(os.path.join(loc, n), 'rb').read() for n in os.listdir(loc) if n.endswith('.csv')})
    tm = {(os.path.basename(p)[:-4] + '.csv', r['key']): r['ko'] for p in glob.glob(os.path.join(TM, 'localisation', '*.tsv'))
          for r in read_tm(p)}
    g = collections.defaultdict(list)
    for (n, k), v in sorted(fr.items()):
        kd = kind_of(k) if re.fullmatch(r'[A-Z][A-Z0-9]{2}(_\w+)?', k) else None
        if not kd or (n, k) not in tm:
            continue
        g[(kd, english(v).strip())].append((n, k, tm[(n, k)]))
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


assert kind_of('ENG') == kind_of('ENG_democracy') == '나라' and kind_of('ENG_ADJ') == kind_of('PAP_democracy_ADJ') == '형용사'
assert kind_of('MON_claim_skadar_title') is None and kind_of('HAS') is None and kind_of('JAN_liberal') == '정당'


if __name__ == '__main__':
    if sys.argv[1] == '--apply':
        apply(sys.argv[2])
    else:
        main(sys.argv[1])
