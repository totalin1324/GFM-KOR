"""번역 저장소 검사: build.py가 통과시키지만 게임에서 깨지는 글을 찾는다. 저장소는 건드리지 않는다.

사용: python3 tools/check_tm.py [기준 커밋, 기본 마지막 릴리스 태그]
  실패 — 전체 줄: 한자, 폰트 범위 밖 한글, 짝 안 맞는 $, $PERC$ 뒤 %, 글자 사이 ?·깨진 기호.
  의심 — 기준 커밋 뒤 바뀐 줄만: 영어와 변수·색상 코드·줄바꿈·¤·용어가 다른 곳(translate.check). 옛 줄은 일부러 다르게 둔 것이 많아 뺀다.
출력: 실패|의심<TAB>파일<TAB>키<TAB>사유. 실패가 있으면 종료 코드 1. 의심은 사람이 읽고 판단한다.
"""
import glob
import os
import re
import subprocess
import sys

from loc import GFM, HANGUL, SUBMODS, TM, entries, first_read, fold, mod_tm, read_tm
from script import targets
from translate import check, english

ROOT = os.path.dirname(TM)
PERC = re.compile(r'\$PERC\$(§.)?%')
# 글자가 깨져 남은 자국: 글자·변수 바로 앞의 ?(퀴?g, 천연자원?금, ?$ACTOR$?의), 이어진 ??, 괄호 앞 외국어 ?(Łod?), 기호 ´ ¸, °?
MOJIBAKE = re.compile(r'\?(?=[가-힣A-Za-z$?])|[A-Za-z]+\?(?=\))|[´¸]|°\?')


def broken(en, ko):
    """전체 줄에 거는 검사"""
    why = []
    if re.search('[一-鿿]', ko):
        why.append('한자')
    if any('가' <= ch <= '힣' and not HANGUL.fullmatch(ch.encode('cp949')) for ch in ko):
        why.append('범위 밖 한글')
    if ko.count('$') % 2 and not en.count('$') % 2:
        why.append('$ 짝')
    if PERC.search(ko) and not PERC.search(en):
        why.append('$PERC$ 뒤 %')
    # 원문에도 있는 외국어 물음(Vaterland?)은 뺀다
    if len([m for m in MOJIBAKE.findall(ko) if len(m) < 3 or m not in en]) > len(MOJIBAKE.findall(en)):
        why.append('깨진 글자')
    return why


def changed(ref):
    """기준 커밋 뒤 더하거나 고친 (저장소 파일, 키)"""
    out, path = set(), None
    diff = subprocess.run(['git', '-C', ROOT, '-c', 'core.quotepath=off', 'diff', '-U0', ref, '--', 'tm'],
                          capture_output=True, text=True, check=True).stdout
    for line in diff.split('\n'):
        if line.startswith('+++ '):
            path = line[6:].rstrip('\t')
        elif line.startswith('+'):
            out.add((path, line[1:].split('\t')[0]))
    return out


def main():
    ref = sys.argv[1] if len(sys.argv) > 1 else subprocess.run(
        ['git', '-C', ROOT, 'describe', '--tags', '--abbrev=0'], capture_output=True, text=True, check=True).stdout.strip()
    new = changed(ref)
    d = os.path.join(GFM, 'GFM', 'localisation')
    loc_keys = {k.lower() for _, k in first_read({n: open(os.path.join(d, n), 'rb').read()
                                                  for n in os.listdir(d) if n.endswith('.csv')})}
    n_all = n_new = n_bad = n_sus = 0
    for mod in ['GFM', *SUBMODS]:
        for folder in ('localisation', 'events', 'decisions'):
            for p in sorted(glob.glob(os.path.join(mod_tm(mod), folder, '*.tsv'))):
                name = os.path.basename(p)[:-4] + ('.csv' if folder == 'localisation' else '.txt')
                data = open(os.path.join(GFM, mod, folder, name), 'rb').read()
                ens = dict(entries(data)) if folder == 'localisation' else {t[0]: t[1] for t in targets(data, folder, loc_keys)}
                rel = os.path.relpath(p, ROOT)
                for r in read_tm(p):
                    if r['key'] not in ens:
                        continue  # 사라진 키는 build.py·changes.py가 잡는다
                    en, n_all = english(ens[r['key']]), n_all + 1
                    why = broken(en, r['ko'])
                    if why:
                        n_bad += 1
                        print(f"실패\t{rel}\t{r['key']}\t{', '.join(why)}")
                    if (rel, r['key']) in new:
                        n_new += 1
                        sus = check(en.replace('§!', '§W'), fold(r['ko']).replace('§!', '§W'))  # 둘 다 기본색으로 되돌림
                        if sus:
                            n_sus += 1
                            print(f"의심\t{rel}\t{r['key']}\t{', '.join(sus)}")
    print(f'전체 {n_all}줄 중 실패 {n_bad}, {ref} 뒤 바뀐 {n_new}줄 중 의심 {n_sus}')
    return n_bad > 0


if __name__ == '__main__':
    sys.exit(main())
