"""4단계: 바닐라 한패 CSV ↔ 게임 폴더 영어 CSV를 키로 맞대어 용어집 glossary/vanilla.tsv를 만든다.

용어 = 영어 3단어 이하, `$변수$` 없음, 이벤트·뉴스·`_desc` 키 아님, JUNK_EN·JUNK_KEY 아님. 같은 영어에 한글이 여럿이면
status `충돌`, ko에는 가장 많이 쓰인 후보를 넣는다. 사용자가 ko를 고르고 status를 `검수`로 바꾼다.
BOTH_EN은 같은 영어가 서로 다른 것을 가리켜 후보가 모두 맞는 줄: status `둘다맞음`, ko에 후보 전부.
바닐라 원본은 바뀌지 않으므로 한 번만 만든다(검수 내용 보호를 위해 파일이 있으면 멈춘다).
"""
import collections
import csv
import os
import re
import sys

from loc import GFM, entries, first_read, git_files, has_hangul, ko_decode

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KO_DIR = os.path.join(ROOT, 'sources/Victoria 2 HOD KOR 141211/mod/Korean/localisation')
EN_DIR = '/mnt/c/Program Files (x86)/Victotria II/localisation'
OUT = os.path.join(ROOT, 'glossary/vanilla.tsv')
SKIP_KEY = re.compile(r'(EVT|REMOVE_|NEWS|news)|.*_desc$', re.I)  # _desc: 영어는 이름인데 한글은 설명 문장인 경우가 많음
# 한 문장을 여러 키로 나눠 번역해 영어와 한글이 어긋난 조각 (2026-12-03 손으로 검토, 사용자 삭제 승인)
JUNK_EN = {'*', 'in', 'against', 'Military Access.', 'Military Alliance', 'Military Alliance with', 'The province of',
           'proposal.', 'Has', 'MILITARY ALLIANCE', 'Like we care.', 'The Great War.', 'The fleet from', 'They chose',
           'accepted', 'against us by', 'agreed', 'becomes', 'declared war', 'defected to', 'defected to us.',
           'for Military Access.', 'happened', 'has Failed!.', 'has defected to', 'its owner', 'regarding our country!',
           'rejected our', 'to enter a', 'to join their', 'to the despicable', 'to us.', 'us', 'was detected!', 'with',
           '§YThe Great War§!.', 'is', 'is not', 'at least', 'Trouble is brewing'}
# 영어는 용어인데 한글이 문장 조각인 키 (2026-12-03 사용자 승인): 이 키의 한글만 후보에서 뺀다
JUNK_KEY = {'WE_MOBILIZE_1', 'WE_DEMOBILIZE_1', 'IS_NEIGHBOUR_WITH', 'CONTROLS', 'TECH_INVENTIONS_TOOLTIP', 'AIRWINGS',
            'PROJECT_BUILD', 'PROJECT_EXPAND'}
# 같은 영어, 다른 대상 (지역 둘, 선체/도시, 계층/우선순위, 색/장군 특성, 나라/섬)
BOTH_EN = {'Bone', 'Georgia', 'Hull', 'Charleville', 'Onega', 'Middle', 'Yellow', 'Tonga'}


def load(d):
    return {n: open(os.path.join(d, n), 'rb').read() for n in os.listdir(d) if n.endswith('.csv')}


def is_term(key, en):
    return en and len(en.split()) <= 3 and '$' not in en and not SKIP_KEY.match(key) and en not in JUNK_EN \
        and key not in JUNK_KEY


def build(ko_files, en_files, gfm_count):
    """→ 행 목록. 충돌 먼저(GFM 빈도 내림차순), 나머지는 영어 순."""
    ko_by_en = collections.defaultdict(collections.Counter)
    keys = collections.defaultdict(list)
    first_key = {}  # (영어, 한글) → 처음 나온 키
    for name in sorted(en_files):
        ko_entries = dict(entries(ko_files.get(name, b'')))
        for key, en_b in entries(en_files[name]):
            ko_b = ko_entries.get(key)
            en = en_b.decode('cp1252').strip()
            if ko_b is None or not has_hangul(ko_b) or not is_term(key, en):
                continue
            ko = ko_decode(ko_b).strip()
            ko_by_en[en][ko] += 1
            first_key.setdefault((en, ko), key)
            keys[en].append(key)
    rows = []
    for en, c in ko_by_en.items():
        cands = ' / '.join(f'{k}({n}: {first_key[en, k]})' for k, n in c.most_common()) if len(c) > 1 else ''
        status = '바닐라' if len(c) == 1 else '둘다맞음' if en in BOTH_EN else '충돌'
        rows.append({'en': en, 'ko': cands if status == '둘다맞음' else c.most_common(1)[0][0],
                     'status': status, 'candidates': cands,
                     'gfm': gfm_count.get(en, 0), 'keys': ' '.join(keys[en][:5])})
    rows.sort(key=lambda r: (r['status'] != '충돌', -r['gfm'] if r['status'] == '충돌' else 0, r['en']))
    return rows


def main():
    if os.path.exists(OUT):
        sys.exit(f'{OUT} 가 이미 있음 (검수 내용 보호). 다시 만들려면 직접 지울 것')
    commit = os.popen(f'git -C {GFM} rev-parse --short=8 HEAD').read().strip()
    gfm_count = collections.Counter(en.decode('cp1252', 'replace').strip()
                                    for en in first_read(git_files(commit)).values())
    rows = build(load(KO_DIR), load(EN_DIR), gfm_count)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, ['en', 'ko', 'status', 'candidates', 'gfm', 'keys'], delimiter='\t', lineterminator='\n')
        w.writeheader()
        w.writerows(rows)
    s = collections.Counter(r['status'] for r in rows)
    print(f'{OUT}: {len(rows)}개 (충돌 {s["충돌"]}, 둘다맞음 {s["둘다맞음"]}, 바닐라 {s["바닐라"]}), GFM 빈도 기준 커밋 {commit}')


def _selftest():
    ko = {'a.csv': b'h\nK1;\xc3\xb6;x\nK2;\xc3\xb6\xb5\xb5;x\nK3;\xc3\xb6;x\nEVTNAME1;\xc3\xb6;x\nK4;\xc3\xb6;x\n'}
    en = {'a.csv': b'h\nK1;Iron;x\nK2;Iron;x\nK3;Iron;x\nEVTNAME1;Coal;x\nK4;$X$ y;x\n'}
    rows = build(ko, en, {'Iron': 7})
    assert len(rows) == 1 and rows[0]['ko'] == '철' and rows[0]['status'] == '충돌', rows
    assert rows[0]['candidates'] == '철(2: K1) / 철도(1: K2)' and rows[0]['gfm'] == 7, rows
    rows = build({'a.csv': b'h\nK1;\xc3\xb6;x\nK1_desc;\xc3\xb6\xb5\xb5;x\nK2;\xc3\xb6;x\nK3;\xc3\xb6\xb5\xb5;x\nK4;\xc3\xb6;x\n'},
                 {'a.csv': b'h\nK1;Iron;x\nK1_desc;Iron;x\nK2;with;x\nK3;Hull;x\nK4;Hull;x\n'}, {})
    assert [(r['en'], r['status']) for r in rows] == [('Hull', '둘다맞음'), ('Iron', '바닐라')], rows
    assert rows[0]['ko'] == '철도(1: K3) / 철(1: K4)', rows
    rows = build({'a.csv': b'h\nK1;\xc3\xb6;x\nCONTROLS;\xc3\xb6\xb5\xb5;x\n'}, {'a.csv': b'h\nK1;Iron;x\nCONTROLS;Iron;x\n'}, {})
    assert [(r['en'], r['status']) for r in rows] == [('Iron', '바닐라')], rows


if __name__ == '__main__':
    _selftest()
    main()
