"""6단계 순서 3: events·decisions의 지방·주 이름 바꾸기(change_province_name/change_region_name) 한글. 설계: docs/step6-design.md

1. 바꾸는 이름 = 그 지방(주)의 지금 영어 이름(되돌리기) → 저장소 한글
2. 다른 지방·주의 영어 이름과 같고 한글이 하나 → 그 한글
3. 나머지 → Opus 음역 (고유 영어 이름당 한 번, 진행분은 sources/script_names_opus.json에 쌓여 다시 돌리면 이어감)

사용:
  python3 tools/script_names.py <제안.tsv>          # 판정 → 제안 파일 (저장소는 안 건드림)
  python3 tools/script_names.py --apply <제안.tsv>  # 사용자 확인 후: tm/events|decisions/*.tsv에 status `기계`로
서브모드(loc.SUBMODS)도 함께 본다: folder 칸 `<서브모드 폴더>/decisions`, 저장소 tm/submods/<폴더>/
"""
import collections
import csv
import glob
import json
import os
import re
import sys

from loc import GFM, SUBMODS, TM, en_hash, first_read, fold, mod_tm, read_tm, write_tm
from script import targets, walk
from translate import call, english

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
G = os.path.join(GFM, 'GFM')
CACHE = os.path.join(ROOT, 'sources', 'script_names_opus.json')
MODEL = 'opus'
# 원칙: 세션 8 "그 나라 이름 소리대로"(Genzan→겐잔), 2026-12-05 주 이름 원칙(prov_names.RULES_STATES)과 같음
RULES = """You write Korean names for provinces and states that events in the Victoria II mod "Greater Flavor Mod" rename.
Input: JSON {id: "<new English name> | <kind> | file: <script file> | now: <current English name> / <current Korean name>"}.
"now" is the place being renamed (may be missing). The new name is deliberately the local or period name used by whoever renames it.
For each id output a Korean transliteration of the new name following standard Korean loanword rules (외래어 표기법), from the language the name is in (the sound in that language, not the English reading):
- Use the name as given, not a familiar exonym or the modern name: Genzan -> 겐잔 (not 원산), Halab -> 할라브 (not 알레포), Kibris -> 크브르스, Böhmen -> 뵈멘, Ceylon -> 실론, Formosa -> 포르모사.
- A well-known Korean form of the same name in the same language is fine: Moskva -> 모스크바, Wien -> 빈.
- Write a foreign name of several words without spaces: Chaco Boreal -> 차코보레알, Villa Hayes -> 비야아예스. A Korean generic word stays spaced: 솔로몬 제도, 노던 준주.
- English direction words become a prefix: West Borneo -> 서보르네오. Upper/Lower become 상부/하부.
- Chinese, Korean and Japanese names: Chinese names use the Korean reading convention when the current Korean does (Shantung -> 산동); Japanese names are read in Japanese (Genzan -> 겐잔, Keijo -> 게이조); Korean names in Korean (Busan -> 부산).
Output only the name, no notes."""
FIELDS = ['folder', 'file', 'key', 'hash', 'en', 'step', 'ko', 'context']


def loc_tables():
    loc = os.path.join(G, 'localisation')
    fr = first_read({n: open(os.path.join(loc, n), 'rb').read() for n in os.listdir(loc) if n.endswith('.csv')})
    tm = {(os.path.basename(p)[:-4] + '.csv', r['key']): r['ko'] for p in glob.glob(os.path.join(TM, 'localisation', '*.tsv')) for r in read_tm(p)}
    en = {k: english(v).strip() for (n, k), v in fr.items()}
    ko = {k: tm[(n, k)].strip() for (n, k) in fr if (n, k) in tm}
    return fr, en, ko


def norm(s):
    return fold(s).strip().lower()


def collect():
    fr, en, ko = loc_tables()
    loc_keys = {k.lower() for _, k in fr}
    region = {}  # 지방 번호 → 주 키
    for m in re.finditer(r'^\s*([A-Za-z0-9_]+)\s*=\s*\{([^}]*)\}', open(os.path.join(G, 'map', 'region.txt'), encoding='latin-1').read(), re.M):
        for pid in m[2].split():
            region.setdefault(pid, m[1])
    names = collections.defaultdict(set)  # 영어(정규화) → 한글들 (지방·주 전부)
    for k, e in en.items():
        if (re.fullmatch(r'PROV\d+', k) or re.fullmatch(r'[A-Z][A-Z0-9]{2}_\d+', k)) and k in ko and ko[k]:
            names[norm(e)].add(ko[k])
    rows = []
    for mod, folder in [(m, f) for m in ['GFM', *SUBMODS] for f in ('events', 'decisions')]:
        done = {os.path.basename(p)[:-4] + '.txt': {r['key']: r for r in read_tm(p)} for p in glob.glob(os.path.join(mod_tm(mod), folder, '*.tsv'))}
        for p in sorted(glob.glob(os.path.join(GFM, mod, folder, '*.txt'))):
            name, data = os.path.basename(p), open(p, 'rb').read()
            pid_at = {}  # 값 시작 위치 → 바깥 블록 중 가장 가까운 지방 번호
            for stack, k, v, s, e in walk(data):
                if k in ('change_province_name', 'change_region_name'):
                    pid_at[s] = next((b[0] for b in reversed(stack) if b[0].isdigit()), None)
            for key, v, s, e in targets(data, folder, loc_keys):
                field = key.split(':')[1]
                if field not in ('prov', 'state'):
                    continue
                r = done.get(name, {}).get(key)
                if r and r['hash'] == en_hash(v):
                    continue  # 이미 저장소에 있음 (시험 번역 등)
                new, pid = english(v).strip(), pid_at[s]
                cur = ('PROV' + pid if field == 'prov' else region.get(pid)) if pid else None
                row = {'folder': folder if mod == 'GFM' else f'{mod}/{folder}', 'file': name, 'key': key, 'hash': en_hash(v), 'en': new, 'step': '', 'ko': '',
                       'context': f"{field} {pid or '?'} now: {en.get(cur, '?')} / {ko.get(cur, '?')}"}
                cands = names.get(norm(new), set())
                if cur and norm(en.get(cur, '')) == norm(new) and ko.get(cur):
                    row.update(step='1', ko=ko[cur])
                elif len(cands) == 1:
                    row.update(step='2', ko=next(iter(cands)))
                else:
                    row['step'] = '3'
                    if cands:
                        row['context'] += ' | 후보: ' + ', '.join(sorted(cands))
                rows.append(row)
    return rows


def main(out):
    rows = collect()
    todo = {}
    for r in rows:
        if r['step'] == '3':
            todo.setdefault(r['en'], r)  # 고유 영어당 첫 곳의 문맥
    cache = json.load(open(CACHE, encoding='utf-8')) if os.path.exists(CACHE) else {}
    left = [e for e in todo if e not in cache]
    print('곳: ' + ', '.join(f'{s}단계 {n}' for s, n in sorted(collections.Counter(r['step'] for r in rows).items()))
          + f' / 3단계 고유 {len(todo)}, 남은 {len(left)}')
    for i in range(0, len(left), 100):
        part = left[i:i + 100]
        batch = {str(j): f"{e} | {todo[e]['context'].split()[0]} | file: {todo[e]['file']} | {todo[e]['context'].split(' ', 2)[2]}"
                 for j, e in enumerate(part)}
        ko, u = call(MODEL, batch, [], RULES)
        for j, e in enumerate(part):
            if ko.get(str(j), '').strip():
                cache[e] = ko[str(j)].strip()
        json.dump(cache, open(CACHE, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
        print(f'  {i + len(part)}/{len(left)} {u}', flush=True)
    for r in rows:
        if r['step'] == '3':
            r['ko'] = cache.get(r['en'], '')
    with open(out, 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, FIELDS, delimiter='\t', lineterminator='\n')
        w.writeheader()
        w.writerows(rows)
    print(f'한글 없음 {sum(not r["ko"] for r in rows)}곳 → {out}')


def apply(path):
    with open(path, encoding='utf-8', newline='') as f:
        rows = [r for r in csv.DictReader(f, delimiter='\t') if r['ko']]
    by = collections.defaultdict(list)
    for r in rows:
        by[(r['folder'], r['file'])].append(r)
    for (folder, name), rs in by.items():
        *mod, f = folder.split('/')
        p = os.path.join(mod_tm(mod[0] if mod else 'GFM'), f, name[:-4] + '.tsv')
        tm = {t['key']: t for t in read_tm(p)} if os.path.exists(p) else {}
        for r in rs:
            tm[r['key']] = {'key': r['key'], 'hash': r['hash'], 'status': '기계',
                            'source': 'reuse' if r['step'] in '12' else f'claude-{MODEL}', 'ko': r['ko']}
        os.makedirs(os.path.dirname(p), exist_ok=True)
        write_tm(p, list(tm.values()))
    print(f'저장소 반영 {len(rows)}곳, 파일 {len(by)}개')


if __name__ == '__main__':
    if sys.argv[1] == '--apply':
        apply(sys.argv[2])
    else:
        main(sys.argv[1])
