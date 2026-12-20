"""5단계 번역 도구: GFM CSV 하나의 번역 안 된 줄(저장소에 없음·영어 바뀜)을 `claude -p`로 번역 + 자동 검사.

사용: python3 tools/translate.py <[<서브모드 폴더>/localisation/]CSV 이름 | [<서브모드 폴더>/]events/<파일>.txt> [--model sonnet|opus] [--out 폴더]
  --out 없으면 tm/localisation/<이름>.tsv(스크립트는 tm/events/<이름>.tsv)에 status `기계`로 쓰고 의심 줄은 tm/flags.tsv에.
  --out 있으면 저장소는 건드리지 않고 <폴더>/<이름>.tsv, flags.tsv, usage.txt에 쓴다 (모델 비교용).
  events/<파일>.txt: 이벤트 제목·설명·선택지(6단계). 묶음은 이벤트 단위, 같은 영어는 한 번만 번역하고
  다른 파일 저장소에 이미 있는 같은 영어는 그 번역을 씀(source `reuse`).
설계: docs/step5-design.md, docs/step6-design.md
"""
import argparse
import collections
import csv
import glob
import itertools
import json
import os
import re
import subprocess
import sys
import time

from loc import GFM, TM, en_hash, first_read, is_blank, ko_encode, mod_tm, read_tm, script_arg, write_tm
from script import targets

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GLOSSARY = os.path.join(ROOT, 'glossary', 'vanilla.tsv')
BATCH_LINES, BATCH_CHARS = 30, 8000

RULES = """You translate English text from the Victoria II mod "Greater Flavor Mod" into Korean.
Input: JSON object {key: English}. Output: the same keys, each with its Korean translation.
Rules:
- Keep these exactly as they are: $VARIABLE$ tokens, the color codes § + one character (e.g. §Y, §W, §!), the literal two characters \\n, and ¤.
- Never put a Korean letter right after ¤ (it breaks in the game). Put ¤ before the number: 50,000¤ to pay -> ¤50,000을 지불.
- Event descriptions and longer sentences use the formal 합니다 style, like the existing Korean translation. Titles and short labels are noun phrases.
- Country adjective variables ($X_ADJ$, e.g. $FROMCOUNTRY_ADJ$) render in Korean as "프랑스령" ("French territory"), which reads wrongly in most sentences. Keep $X_ADJ$ only when it names a colony or territory of that country (e.g. $COUNTRY_ADJ$ Burundi -> $COUNTRY_ADJ$ 부룬디 = 프랑스령 부룬디). Otherwise replace it with the country name variable without _ADJ (e.g. $FROMCOUNTRY_ADJ$ diplomats -> $FROMCOUNTRY$ 외교관들, $COUNTRY_ADJ$ government -> $COUNTRY$ 정부).
- After a $VARIABLE$ whose final consonant is unknown, write particles as 이(가), 은(는), 을(를), 와(과), (으)로.
- Spacing follows standard Korean orthography (표준 맞춤법).
- The glossary comes from the vanilla Korean game UI. Use a term when the English is used as that game term; ignore it when the word is used in its ordinary sense. When a term lists several candidates, pick the one that fits how the word is used in that sentence (e.g. a party name vs an ideology).
- Person and place names: standard Korean transliteration. Do not leave English words untranslated unless they are code tokens above.
- Chinese person names use the Sino-Korean reading of their characters: Liu Shan Bang (劉善邦) -> 유선방, Liu Asheng (劉阿生) -> 유아생."""

RULES_SCRIPT = RULES + """
- Keys are <event id>:<field>:<n>. title = event title, desc = event description, opt = a choice button the player clicks. Keys with the same event id belong to one event: read them together and keep names and terms consistent within it.
- opt (choice buttons) uses the plain 해라체/반말 of the existing Korean translation, not 합니다/합시다: 좋아!, 매각하는 것이 좋겠다, 책을 금지하라!, 지금 참정권을 줄 생각은 없다.
- Colored effect notes in a choice (e.g. §RDeclare war on Brunei§W, §RThis will end your game§W, §RGain 5 infamy§W) are short noun phrases: §R브루나이에 선전포고§W, §R게임 종료§W, §R악명 5 증가§W."""

SCHEMA = json.dumps({'type': 'object', 'properties': {'t': {'type': 'object', 'additionalProperties': {'type': 'string'}}},
                     'required': ['t']})

VAR = re.compile(r'\$[^$\s]+\$')
COLOR = re.compile(r'§.')
WORD = re.compile(r'[A-Za-z]{3,}')


def english(b):
    try:
        return b.decode('utf-8')
    except UnicodeDecodeError:
        return b.decode('cp1252', 'replace')


def load_glossary():
    with open(GLOSSARY, encoding='utf-8', newline='') as f:
        rows = list(csv.DictReader(f, delimiter='\t'))
    # 소문자 한 단어(and, our, we…)는 바닐라 UI 조각이라 문장 번역엔 방해 → 뺌
    return [(re.compile(r'(?<![A-Za-z])' + re.escape(r['en']) + r'(?![A-Za-z])'), r) for r in rows
            if not re.fullmatch(r'[a-z]+', r['en'])]


def terms_for(text, glossary):
    """묶음 영어에 나오는 용어 → 프롬프트 줄. 충돌(쓰임새가 갈림)은 후보 전부."""
    out = []
    for pat, r in glossary:
        if pat.search(text):
            out.append(f"{r['en']} => {r['candidates']}" if r['status'] == '충돌' else f"{r['en']} => {r['ko']}")
    return out


def check(en, ko, glossary_hits=()):
    """자동 검사(결정 9 ①). 의심 사유 목록."""
    why = []
    if sorted(set(v.replace('_ADJ$', '$') for v in VAR.findall(en))) != sorted(set(v.replace('_ADJ$', '$') for v in VAR.findall(ko))):  # _ADJ → 나라 이름 변수로 바꿔 씀
        why.append('변수')
    if COLOR.findall(en) != COLOR.findall(ko):
        why.append('색상 코드')
    if en.count('\\n') != ko.count('\\n'):
        why.append('줄바꿈')
    if en.count('¤') != ko.count('¤'):
        why.append('¤')
    try:
        ko_encode(ko)
    except UnicodeEncodeError:
        why.append('CP949 불가 글자')
    rest = COLOR.sub('', VAR.sub('', ko)).replace('\\n', '')
    if WORD.search(rest):
        why.append('영어 잔존')
    for r in glossary_hits:
        if ' ' not in r['en']:
            continue  # 한 단어(War, King…)는 문장에서 평범한 뜻으로도 쓰여 오탐이 많음 → 여러 단어 용어만 검사
        cands = [r['ko']] + re.findall(r'(?:^| / )([^/(]+)\(', r['candidates'])
        if not any(c.strip() and c.strip().replace(' ', '') in ko.replace(' ', '') for c in cands):
            why.append(f"용어 {r['en']}")
    return why


def call(model, batch, terms, rules=RULES):
    prompt = ('Glossary:\n' + '\n'.join(terms) + '\n\n' if terms else '') + json.dumps(batch, ensure_ascii=False)
    t = time.time()
    p = subprocess.run(['claude', '-p', '--model', model, '--tools', '', '--no-session-persistence',
                        '--setting-sources', '', '--strict-mcp-config', '--system-prompt', rules,
                        '--output-format', 'json', '--json-schema', SCHEMA],
                       input=prompt, capture_output=True, text=True, cwd='/tmp')
    d = json.loads(p.stdout)
    assert not d.get('is_error'), d.get('result')
    u = d['usage']
    return d['structured_output']['t'], {'sec': round(time.time() - t, 1), 'in': u['input_tokens'] + u['cache_creation_input_tokens']
                                          + u['cache_read_input_tokens'], 'out': u['output_tokens'], 'usd': d['total_cost_usd']}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('csv')
    ap.add_argument('--model', default='sonnet')
    ap.add_argument('--out')
    a = ap.parse_args()

    if a.csv.endswith('.txt'):
        mod, folder, name = script_arg(a.csv)
        assert folder == 'events', a.csv
        rules = RULES_SCRIPT
        tm_path = os.path.join(mod_tm(mod), 'events', name[:-4] + '.tsv')
        tm = {r['key']: r for r in read_tm(tm_path)} if os.path.exists(tm_path) else {}
        found = event_texts(name, mod)
        hashes = {k: en_hash(en) for k, en in found}
        todo = {k: english(en) for k, en in found
                if re.search(r'[A-Za-z]', VAR.sub('', english(en))) and (k not in tm or tm[k]['hash'] != hashes[k])}
        # 다른 파일 저장소에 같은 영어(해시)의 문장 번역이 있으면 그대로 씀
        known = {}
        for p in glob.glob(os.path.join(TM, 'events', '*.tsv')) + glob.glob(os.path.join(TM, 'submods', '*', 'events', '*.tsv')):
            for r in read_tm(p):
                if r['key'].split(':')[1] in ('title', 'desc', 'opt') and r['status'] in ('기계', '검수'):
                    known.setdefault(r['hash'], r['ko'])
        reuse = {k: known[hashes[k]] for k in todo if hashes[k] in known}
        # 같은 영어는 처음 나온 키 하나만 번역 → copies[처음 키] = 나머지 키들
        first, copies = {}, collections.defaultdict(list)
        for k in todo:
            if k in reuse:
                continue
            if todo[k] in first:
                copies[first[todo[k]]].append(k)
            else:
                first[todo[k]] = k
        send = list(first.values())
        units = [list(g) for _, g in itertools.groupby(send, key=lambda k: k.split(':')[0])]  # 이벤트 단위
        print(f'{a.csv}: 번역 대상 {len(todo)}곳 (다른 파일 재사용 {len(reuse)}, 같은 영어 {len(todo) - len(reuse) - len(send)}곳 생략 → '
              f'보낼 {len(send)}줄, 이벤트 {len(units)}개), 모델 {a.model}')
    else:
        mod, folder, name = script_arg(a.csv) if '/' in a.csv else ('GFM', 'localisation', a.csv)
        assert folder == 'localisation', a.csv
        rules = RULES
        loc = os.path.join(GFM, mod, 'localisation')
        files = {n: open(os.path.join(loc, n), 'rb').read() for n in os.listdir(loc) if n.endswith('.csv')}
        assert name in files, a.csv
        tm_path = os.path.join(mod_tm(mod), 'localisation', name[:-4] + '.tsv')
        tm = {r['key']: r for r in read_tm(tm_path)} if os.path.exists(tm_path) else {}
        todo = {k: english(en) for (n, k), en in first_read(files).items()
                if n == name and not is_blank(en) and re.search(rb'[A-Za-z]', re.sub(rb'\$[^$]+\$', b'', en))  # 글자 없음·변수만 있는 줄은 영어 그대로
                and (k not in tm or tm[k]['hash'] != en_hash(en))}
        hashes = {k: en_hash(en) for (n, k), en in first_read(files).items() if n == name}
        reuse, copies, units = {}, {}, [[k] for k in todo]
        print(f'{a.csv}: 번역 대상 {len(todo)}줄, 모델 {a.model}')

    out_dir = a.out or None
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
        res_path, flag_path = os.path.join(out_dir, name[:-4] + '.tsv'), os.path.join(out_dir, 'flags.tsv')
        results = {}
    for k, t in reuse.items():
        row = {'key': k, 'hash': hashes[k], 'status': '기계', 'source': 'reuse', 'ko': t}
        if out_dir:
            results[k] = row
        else:
            tm[k] = row
    glossary = load_glossary()
    flags, usage = [], []

    while units:
        batch, size = {}, 0
        while units and (not batch or (len(batch) + len(units[0]) <= BATCH_LINES
                                       and size + sum(len(todo[k]) for k in units[0]) <= BATCH_CHARS)):
            for k in units.pop(0):
                batch[k] = todo[k]
                size += len(todo[k])
        text = '\n'.join(batch.values())
        terms = terms_for(text, glossary)
        ko, u = call(a.model, batch, terms, rules)
        usage.append(u)
        print(f'  묶음 {len(usage)}: {len(batch)}줄 {size}자, 용어 {len(terms)}개 → {u}')
        for k, en in batch.items():
            t = ko.get(k)
            if t is None:
                flags.append((a.csv, k, '응답 누락'))
                continue
            hits = [r for pat, r in glossary if pat.search(en)]
            flags += [(a.csv, k, w) for w in check(en, t, hits)]
            for kk in [k] + copies.get(k, []):
                row = {'key': kk, 'hash': hashes[kk], 'status': '기계', 'source': f'claude-{a.model}', 'ko': t}
                if out_dir:
                    results[kk] = row
                else:
                    tm[kk] = row
        # 묶음마다 저장 → 끊겨도 이어서 실행
        if out_dir:
            write_tm(res_path, list(results.values()))
        else:
            os.makedirs(os.path.dirname(tm_path), exist_ok=True)
            write_tm(tm_path, list(tm.values()))
    if reuse and not usage:  # 재사용만 있으면 위 묶음 저장이 안 돌았음
        if out_dir:
            write_tm(res_path, list(results.values()))
        else:
            os.makedirs(os.path.dirname(tm_path), exist_ok=True)
            write_tm(tm_path, list(tm.values()))

    if not out_dir:
        flag_path = os.path.join(TM, 'flags.tsv')
        old = []
        if os.path.exists(flag_path):
            with open(flag_path, encoding='utf-8', newline='') as f:
                old = [r for r in csv.reader(f, delimiter='\t')][1:]
        done = {(a.csv, k) for k in todo}
        flags = [tuple(r) for r in old if (r[0], r[1]) not in done] + flags
    with open(flag_path, 'w', encoding='utf-8', newline='') as f:
        w = csv.writer(f, delimiter='\t', lineterminator='\n')
        w.writerow(['file', 'key', 'reason'])
        w.writerows(flags)
    total = {x: round(sum(u[x] for u in usage), 4) for x in ('sec', 'in', 'out', 'usd')}
    summary = f'{a.csv} {a.model}: {len(todo)}줄, 묶음 {len(usage)}, 합계 {total}, 의심 {len({f[1] for f in flags if f[0] == a.csv})}줄'
    print(summary)
    if out_dir:
        open(os.path.join(out_dir, 'usage.txt'), 'w', encoding='utf-8').write(summary + '\n')


def event_texts(name, mod='GFM'):
    """<mod>/events/<name>의 이벤트 제목·설명·선택지 [(키, 영어 바이트)] (파일 안 순서). 키 값은 GFM 본편 CSV로 가림"""
    src = os.path.join(GFM, mod, 'events', name)
    assert os.path.exists(src), name
    loc = os.path.join(GFM, 'GFM', 'localisation')
    loc_keys = {k.lower() for _, k in first_read({n: open(os.path.join(loc, n), 'rb').read()
                                                  for n in os.listdir(loc) if n.endswith('.csv')})}
    return [(k, en) for k, en, _, _ in targets(open(src, 'rb').read(), 'events', loc_keys)
            if k.split(':')[1] in ('title', 'desc', 'opt')]


def _selftest():
    assert check('Hello $COUNTRY$', '$COUNTRY$ 안녕') == []
    assert check('§YWar§W begins $X$', '§Y전쟁§W 시작') == ['변수']
    assert check('§YWar§W', '전쟁') == ['색상 코드']
    assert check('$FROMCOUNTRY_ADJ$ diplomats', '$FROMCOUNTRY$ 외교관들') == []
    assert check('a\\nb', '가나') == ['줄바꿈']
    assert check('The King', '그 King') == ['영어 잔존']
    assert check('The King', '그 왕', [{'en': 'King', 'ko': '폐하', 'candidates': ''}]) == []  # 한 단어는 검사 안 함
    r = {'en': 'The Fascist Faction', 'ko': '파시스트당', 'candidates': '파시스트당(80: A) / 파시스트(1: B)'}
    assert check('The Fascist Faction rises', '파시스트 세력이 부상', [r]) == []  # 후보 '파시스트' 포함
    assert check('The Fascist Faction rises', '극우 세력이 부상', [r]) == ['용어 The Fascist Faction']


if __name__ == '__main__':
    _selftest()
    main()
