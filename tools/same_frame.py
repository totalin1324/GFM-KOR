"""같은 틀 문장 검사: 영어가 이름·숫자만 다른 이벤트 문장끼리 한글 표현이 갈린 묶음을 찾는다.

사용: python3 tools/same_frame.py [[<서브모드 폴더>/]events/<파일>.txt ...]   (없으면 tm/events·서브모드 전부)
  영어에서 대문자로 시작하는 낱말·숫자를 가린 틀이 같은 줄(소문자 낱말 4개 이상)을 묶는다.
  묶음에서 가장 흔한 한글을 대표로, 대표와의 한글 어절 차이가 영어 낱말 차이보다 큰 줄을 의심으로 낸다.
  이름이 여러 어절이거나 영어 자체가 다른 줄도 잡히니 결과는 사람이 읽고 판단한다(세션 21).
"""
import collections
import difflib
import os
import re
import sys

from loc import SUBMODS, mod_tm, script_arg
from translate import event_texts

NAME = re.compile(r"(?:\b(?:(?:al-)?[A-Z][\w'\-]*|\d[\d,.]*)\b[\s,]*)+")  # 대문자로 시작하는 낱말·숫자 연속


def frame(en):
    return re.sub(r'\s+', ' ', NAME.sub('@ ', en)).strip()


def diff_count(a, b):
    sm = difflib.SequenceMatcher(None, a.split(), b.split(), autojunk=False)
    return sum(max(i2 - i1, j2 - j1) for op, i1, i2, j1, j2 in sm.get_opcodes() if op != 'equal')


def suspects(rows):
    """rows: [(파일, 키, 영어, 한글)] → [(틀, 대표 영어, 대표 한글, [의심 행])] 의심 많은 순."""
    groups = collections.defaultdict(list)
    for r in rows:
        f = frame(r[2])
        if len(re.findall(r'\b[a-z]+\b', f)) >= 4:
            groups[f].append(r)
    out = []
    for f, g in groups.items():
        base = collections.Counter(r[3] for r in g).most_common(1)[0][0]
        ben = next(r[2] for r in g if r[3] == base)
        bad = [r for r in g if r[3] != base and diff_count(base, r[3]) > diff_count(ben, r[2])]
        if bad:
            out.append((f, ben, base, bad))
    return sorted(out, key=lambda o: -len(o[3]))


def main():
    args = sys.argv[1:] or [(m + '/' if m != 'GFM' else '') + 'events/' + n[:-4] + '.txt' for m in ['GFM', *SUBMODS]
                            if os.path.isdir(os.path.join(mod_tm(m), 'events')) for n in sorted(os.listdir(os.path.join(mod_tm(m), 'events')))]
    rows = []
    for arg in args:
        mod, _, name = script_arg(arg)
        lines = open(os.path.join(mod_tm(mod), 'events', name[:-4] + '.tsv'), encoding='utf-8').read().splitlines()[1:]
        ko = {c[0]: c[4] for c in (l.split('\t') for l in lines)}
        label = name if mod == 'GFM' else f'{mod}/{name}'
        rows += [(label, k, en.decode('cp1252'), ko[k]) for k, en in event_texts(name, mod) if k in ko]
    out = suspects(rows)
    print(f'의심 묶음 {len(out)}개, 의심 줄 {sum(len(o[3]) for o in out)}개')
    for f, ben, base, bad in out:
        print(f'\n### {len(bad)}줄  틀: {f}\n  대표 EN: {ben}\n  대표 KO: {base}')
        for name, k, en, ko in bad:
            print(f'  - {name} {k}\n    EN: {en}\n    KO: {ko}')


def _selftest():
    assert frame('Without a land connection to Thaba Bosiu, its owners') == '@ a land connection to @ its owners'
    assert frame('We demand 50,000 from al-Jahra.') == '@ demand @ from @ .'
    rows = [('f', 'a', 'Without a land connection to Teschen, we take it.', '테신과 육로로 끊겨 우리가 차지한다.'),
            ('f', 'b', 'Without a land connection to Peja, we take it.', '페야와 육로로 끊겨 우리가 차지한다.'),
            ('f', 'c', 'Without a land connection to Waw, we take it.', '와우와 육로가 없어 우리는 장악한다.')]
    assert [r[1] for r in suspects(rows)[0][3]] == ['c']


if __name__ == '__main__':
    _selftest()
    main()
