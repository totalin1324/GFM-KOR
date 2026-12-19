"""지명 검사: 문장에 나온 지방 영어 이름의 지도 한글이 번역에 없는 줄을 찾는다.

사용: python3 tools/place_names.py [events | loc]   (없으면 둘 다)
  events: 이벤트 제목·설명·선택지(tm/events, 서브모드 tm/submods/*/events). loc: localisation CSV 문장(지방 이름 줄 제외), 디시전 줄은 [디시전] 표시.
  지도 이름 = PROV 키(먼저 읽히는 파일 기준)의 저장소 한글. 공백을 빼고 비교한다.
  일반 낱말·인물 이름과 겹쳐 잘못 걸리는 줄도 나오니 사람이 읽고 판단한다(세션 21: 이벤트 219줄 중 약 40줄).
  지도 이름이 틀린 경우도 있다(세션 21: Essequibo 에스퀴보 → 에세키보). 이벤트를 지도에 맞추기 전에 지도 이름도 본다.
"""
import collections
import os
import re
import sys

from loc import GFM, SUBMODS, TM, first_read, mod_tm
from translate import event_texts

LOC = os.path.join(GFM, 'GFM', 'localisation')
# 일반 영어 낱말이라 문장에서 지방 이름이 아닌 경우가 대부분인 것
STOP = {'Island', 'Man', 'Say', 'Providence', 'Highlands', 'Ascension', 'Rote', 'Duba'}


def tm_ko(folder, root=TM):
    out = {}
    for t in os.listdir(os.path.join(root, folder)):
        for line in open(os.path.join(root, folder, t), encoding='utf-8').read().splitlines()[1:]:
            c = line.split('\t')
            out[(t[:-4], c[0])] = c[4]
    return out


def loc_en():
    return {(f[:-4], k): e.decode('cp1252', 'replace').strip()
            for (f, k), e in first_read({n: open(os.path.join(LOC, n), 'rb').read()
                                         for n in os.listdir(LOC) if n.endswith('.csv')}).items()}


def map_names(en, ko):
    names = collections.defaultdict(set)
    for fk, e in en.items():
        if re.fullmatch(r'PROV\d+', fk[1]) and fk in ko and len(e) >= 3 and e not in STOP:
            names[e].add(ko[fk])
    return names


def decision_names():
    """decisions/*.txt의 political_decisions 바로 안 이름들."""
    out = set()
    d = os.path.join(GFM, 'GFM', 'decisions')
    for n in os.listdir(d):
        text = re.sub(r'#[^\n]*', '', open(os.path.join(d, n), 'rb').read().decode('cp1252', 'replace'))
        depth = 0
        for m in re.finditer(r'(\w+)\s*=\s*\{|\{|\}', text):
            if m.group(0) == '}':
                depth -= 1
                continue
            if m.group(1) and depth == 1:
                out.add(m.group(1))
            depth += 1
    return out


def check(rows, names):
    """rows: [(파일, 키, 영어, 한글)] → [(지명, 파일, 키, 영어, 한글)]"""
    pat = re.compile(r"(?<![\w'-])(" + '|'.join(map(re.escape, sorted(names, key=len, reverse=True))) + r")(?![\w'-])")
    out = []
    for f, k, e, ko in rows:
        kk = ko.replace(' ', '')
        for m in sorted(set(pat.findall(e))):
            if not any(v.replace(' ', '') in kk for v in names[m]):
                out.append((m, f, k, e, ko))
    return out


def main():
    what = sys.argv[1:] or ['events', 'loc']
    en, ko = loc_en(), tm_ko('localisation')
    names = map_names(en, ko)
    rows = []
    if 'events' in what:
        for mod in ['GFM', *SUBMODS]:
            if not os.path.isdir(os.path.join(mod_tm(mod), 'events')):
                continue
            eko = tm_ko('events', mod_tm(mod))
            pre = '' if mod == 'GFM' else mod + '/'
            for f in sorted({f for f, _ in eko}):
                rows += [(f'{pre}events/{f}', k, e.decode('cp1252'), eko[(f, k)])
                         for k, e in event_texts(f + '.txt', mod) if (f, k) in eko]
    if 'loc' in what:
        dec = decision_names()
        for (f, k), e in en.items():
            if (f, k) in ko and not re.fullmatch(r'PROV\d+', k):
                tag = ' [디시전]' if re.sub(r'_(title|desc)$', '', k) in dec and k != re.sub(r'_(title|desc)$', '', k) else ''
                rows.append((f + tag, k, e, ko[(f, k)]))
    hits = check(rows, names)
    by = collections.defaultdict(list)
    for h in hits:
        by[h[0]].append(h)
    print(f'지도 지방 이름 {len(names)}개, 검사 줄 {len(rows)}, 의심 {len(hits)}줄 (디시전 {sum("[디시전]" in h[1] for h in hits)}), 지명 {len(by)}개')
    for n, hs in sorted(by.items(), key=lambda x: -len(x[1])):
        print(f'\n## {n} → {"/".join(sorted(names[n]))} ({len(hs)})')
        for _, f, k, e, k_o in hs:
            i = e.find(n)
            print(f'  {f}|{k}\n    E: …{e[max(0, i - 60):i + len(n) + 40]}…\n    K: {k_o[:200]}')


def _selftest():
    names = {'Teschen': {'테신'}, 'Santa Bárbara': {'산타바르바라'}}
    rows = [('f', 'a', 'The Loss of Teschen', '테셴 상실'), ('f', 'b', 'Teschen', '테 신'),
            ('f', 'c', 'Teschener cheese', '치즈'), ('f', 'd', 'Battle of Santa Bárbara', '산타 바르바라 전투')]
    assert [h[2] for h in check(rows, names)] == ['a']


if __name__ == '__main__':
    _selftest()
    main()
