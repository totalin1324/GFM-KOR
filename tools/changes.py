"""8단계 갱신 흐름: GFM을 pull한 뒤 다시 번역할 곳과 지울 저장소 줄을 본편·서브모드 함께 보인다. 저장소는 건드리지 않는다.

사용: python3 tools/changes.py [옛 GFM 커밋]
  번역: translate.py로 돌릴 CSV·이벤트 파일(새 줄·영어 바뀐 줄 수), script_names.py로 돌릴 지방·주 이름 바꾸기.
  지울 줄: GFM에서 사라지거나 다른 파일로 옮겨 간 키의 저장소 줄(남으면 build.py가 멈춤).
  옛 커밋을 주면 영어 바뀐 줄을 옛 영어와 견줘 공백·문장부호만 바뀐 줄을 따로 보인다(옛 번역을 되살릴 줄).
절차: docs/plan.md 8단계
"""
import collections
import glob
import os
import re
import subprocess
import sys

import loc
from loc import SUBMODS, en_hash, first_read, git_files, mod_tm, read_tm
from script import targets
from translate import VAR, english


def has_text(en):
    """translate.py와 같은 기준: 변수를 빼고 영문자가 남는 줄만 번역 대상"""
    return bool(re.search(r'[A-Za-z]', VAR.sub('', english(en))))


def only_punct(a, b):
    return re.sub(r'[\W_]', '', english(a)) == re.sub(r'[\W_]', '', english(b))


def old_file(commit, path):
    r = subprocess.run(['git', '-C', loc.GFM, 'show', f'{commit}:{path}'], capture_output=True)
    return r.stdout if r.returncode == 0 else None


def collect(old=None):
    """→ (todo {(도구, 인자): [(키, 새|바뀜|공백·문장부호만)]}, stale [(저장소 파일, 키, 사유)])"""
    todo, stale = collections.defaultdict(list), []
    src = os.path.join(loc.GFM, 'GFM', 'localisation')
    cur = first_read({n: open(os.path.join(src, n), 'rb').read() for n in os.listdir(src) if n.endswith('.csv')})
    prev = first_read(git_files(old)) if old else {}
    where = {k: n for n, k in cur}

    def kind(row, en, old_en):
        if not row:
            return '새'
        if old_en is not None and en_hash(old_en) == row['hash'] and only_punct(old_en, en):
            return '공백·문장부호만'
        return '바뀜'

    # localisation (본편 + 글 파일이 있는 서브모드)
    for mod in ['GFM', *SUBMODS]:
        if mod != 'GFM':
            src = os.path.join(loc.GFM, mod, 'localisation')
            if not os.path.isdir(src):
                continue
            cur_m = first_read({n: open(os.path.join(src, n), 'rb').read() for n in os.listdir(src) if n.endswith('.csv')})
            prev_m = first_read(git_files(old, f'{mod}/localisation')) if old and old_file(old, f'{mod}/localisation') else {}
            where_m = {k: n for n, k in cur_m}
        else:
            cur_m, prev_m, where_m = cur, prev, where
        tm_files = glob.glob(os.path.join(mod_tm(mod), 'localisation', '*.tsv'))
        for p in sorted(tm_files):
            name = os.path.basename(p)[:-4] + '.csv'
            for r in read_tm(p):
                if (name, r['key']) not in cur_m:
                    moved = where_m.get(r['key'])
                    stale.append((p, r['key'], f'{moved}로 옮겨 감' if moved else 'GFM에서 사라짐'))
        rows = {(os.path.basename(p)[:-4] + '.csv', r['key']): r for p in tm_files for r in read_tm(p)}
        for (n, k), en in cur_m.items():
            r = rows.get((n, k))
            if has_text(en) and (not r or r['hash'] != en_hash(en)):
                arg = n if mod == 'GFM' else f'{mod}/localisation/{n}'
                todo[('translate.py', arg)].append((k, kind(r, en, prev_m.get((n, k)))))

    # events·decisions (본편 + 서브모드)
    loc_keys = {k.lower() for _, k in cur}
    for mod in ['GFM', *SUBMODS]:
        for folder in ('events', 'decisions'):
            tm = {os.path.basename(p)[:-4] + '.txt': (p, {r['key']: r for r in read_tm(p)})
                  for p in glob.glob(os.path.join(mod_tm(mod), folder, '*.tsv'))}
            found = {}
            for p in sorted(glob.glob(os.path.join(loc.GFM, mod, folder, '*.txt'))):
                name = os.path.basename(p)
                found[name] = targets(open(p, 'rb').read(), folder, loc_keys)
            for name, (p, rs) in tm.items():
                keys = {t[0] for t in found.get(name, [])}
                stale += [(p, k, 'GFM에서 사라짐') for k in rs if k not in keys]
            for name, ts in found.items():
                rs = tm.get(name, (None, {}))[1]
                old_data = old_file(old, f'{mod}/{folder}/{name}') if old else None
                old_en = {k: en for k, en, _, _ in targets(old_data, folder, loc_keys)} if old_data else {}
                arg = ('' if mod == 'GFM' else mod + '/') + f'{folder}/{name}'
                for k, en, _, _ in ts:
                    r = rs.get(k)
                    if has_text(en) and (not r or r['hash'] != en_hash(en)):
                        tool = 'script_names.py' if k.split(':')[1] in ('prov', 'state') else 'translate.py'
                        todo[(tool, arg)].append((k, kind(r, en, old_en.get(k))))
    return todo, stale


def main():
    assert only_punct(b'Hello, world.', b'Hello world') and not only_punct(b'Hello', b'Hallo')
    old = sys.argv[1] if len(sys.argv) > 1 else None
    head = subprocess.run(['git', '-C', loc.GFM, 'rev-parse', '--short=8', 'HEAD'], capture_output=True, text=True).stdout.strip()
    todo, stale = collect(old)
    print(f'GFM {head}' + (f' (옛 커밋 {old}와 견줌)' if old else ''))
    print('\n[번역] translate.py <인자> --model opus / 지방·주 이름은 script_names.py <제안.tsv> 한 번')
    for (tool, arg), items in sorted(todo.items()):
        c = collections.Counter(kd for _, kd in items)
        print(f'  {tool:16} {arg}: {len(items)}곳 (' + ', '.join(f'{kd} {v}' for kd, v in c.most_common()) + ')')
    punct = [(arg, k) for (_, arg), items in todo.items() for k, kd in items if kd == '공백·문장부호만']
    if punct:
        print('\n[공백·문장부호만 바뀜] 번역 뒤 옛 번역으로 되살릴 줄')
        for arg, k in punct:
            print(f'  {arg}\t{k}')
    print(f'\n[지울 저장소 줄] {len(stale)}줄')
    for p, k, why in stale:
        print(f'  {os.path.relpath(p, os.path.dirname(loc.TM))}\t{k}\t{why}')


if __name__ == '__main__':
    main()
