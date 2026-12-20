"""5단계 2차 검토(결정 9 ②): 번역한 모델과 다른 모델이 기계 번역 줄을 읽고 의심 줄만 표시.

사용: python3 tools/review.py <[<서브모드 폴더>/localisation/]CSV 이름 | [<서브모드 폴더>/]events/<파일>.txt> [--model sonnet] [--tm 번역.tsv] [--out flags.tsv]
  events/: 이벤트 제목·설명·선택지를 이벤트 단위로 묶어 검토(저장소 tm/events/<이름>.tsv).
  대상은 저장소(또는 --tm)의 status `기계` 줄. 의심 줄은 tm/flags.tsv에 사유 `검토: …`로 (그 파일의 이전 `검토:` 줄은 교체).
  --out 있으면 저장소 flags는 건드리지 않고 그 파일에 쓴다 (측정용).
"""
import argparse
import csv
import itertools
import os

from loc import GFM, TM, first_read, mod_tm, read_tm, script_arg
from translate import BATCH_CHARS, BATCH_LINES, call, english, event_texts, load_glossary, terms_for

RULES = """You review Korean translations of English text from the Victoria II mod "Greater Flavor Mod".
Input: JSON object {key: {"en": English, "ko": Korean}}. Output: only the keys whose Korean has a real problem, each with a one-sentence reason in Korean that names the fix (e.g. "Sublime Porte는 오스만 정부를 가리키는 말인데 '오스만 부관'으로 오역 → '오스만 정부'"). Output an empty object if nothing is wrong.
Flag:
- Meaning errors: mistranslated words or idioms, wrong subject/object (who does what to whom), negation flipped, numbers changed.
- Omitted or added content (a clause, sentence or name missing or invented).
- Wrong proper nouns: a person, place, title or institution rendered as something else.
- Korean a player would misread or find garbled.
Do not flag:
- Style or wording preferences when the meaning is right; spacing; formal 합니다 style.
- Particles written 이(가), 은(는), 을(를), 와(과), (으)로 after $VARIABLE$ tokens (intended).
- $X_ADJ$ replaced by $X$ (intended: "$FROMCOUNTRY_ADJ$ diplomats" -> "$FROMCOUNTRY$ 외교관들").
- Transliteration spelling variants of the same name.
- $VARIABLE$, § color codes, \\n, ¤ (checked elsewhere).
The glossary is vanilla game UI Korean; a translation may differ from it when the English word is used in its ordinary sense."""
RULES_EVENTS = RULES + """
Event text keys are <event id>:<title|desc|opt>:<n>. Intended, do not flag: choices (opt) in 반말; colored effect notes in a choice as short noun phrases (§R악명 5 증가§W); Chinese person names in Sino-Korean reading (Liu Asheng -> 유아생)."""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('csv')
    ap.add_argument('--model', default='sonnet')
    ap.add_argument('--tm')
    ap.add_argument('--out')
    a = ap.parse_args()

    if a.csv.endswith('.txt'):
        mod, folder, name = script_arg(a.csv)
        assert folder == 'events', a.csv
        rules = RULES_EVENTS
        en = {k: english(v) for k, v in event_texts(name, mod)}
        tm_path = os.path.join(mod_tm(mod), 'events', name[:-4] + '.tsv')
    else:
        mod, folder, name = script_arg(a.csv) if '/' in a.csv else ('GFM', 'localisation', a.csv)
        assert folder == 'localisation', a.csv
        rules = RULES
        loc = os.path.join(GFM, mod, 'localisation')
        files = {n: open(os.path.join(loc, n), 'rb').read() for n in os.listdir(loc) if n.endswith('.csv')}
        assert name in files, a.csv
        en = {k: english(v) for (n, k), v in first_read(files).items() if n == name}
        tm_path = os.path.join(mod_tm(mod), 'localisation', name[:-4] + '.tsv')
    rows = read_tm(a.tm or tm_path)
    todo = {r['key']: {'en': en[r['key']], 'ko': r['ko']} for r in rows if r['status'] == '기계' and r['key'] in en}
    print(f'{a.csv}: 검토 대상 {len(todo)}줄, 모델 {a.model}')

    glossary = load_glossary()
    flags, usage = [], []
    # 이벤트 단위(키 앞 id)로 묶어 한 이벤트가 묶음 사이에서 안 쪼개지게. CSV 키는 ':'가 없어 한 줄씩
    units = [list(g) for _, g in itertools.groupby(todo, key=lambda k: k.split(':')[0])]
    while units:
        batch, size = {}, 0
        while units and (not batch or (len(batch) + len(units[0]) <= BATCH_LINES
                                       and size + sum(len(todo[k]['en']) for k in units[0]) <= BATCH_CHARS)):
            for k in units.pop(0):
                batch[k] = todo[k]
                size += len(todo[k]['en'])
        terms = terms_for('\n'.join(v['en'] for v in batch.values()), glossary)
        got, u = call(a.model, batch, terms, rules)
        usage.append(u)
        flags += [(a.csv, k, '검토: ' + why.strip()) for k, why in got.items() if k in batch and why.strip()]
        print(f'  묶음 {len(usage)}: {len(batch)}줄, 의심 {sum(1 for k in got if k in batch)} → {u}')

    flag_path = a.out or os.path.join(TM, 'flags.tsv')
    old = []
    if not a.out and os.path.exists(flag_path):
        with open(flag_path, encoding='utf-8', newline='') as f:
            old = [tuple(r) for r in csv.reader(f, delimiter='\t')][1:]
    keep = [r for r in old if not (r[0] == a.csv and r[2].startswith('검토: '))]
    with open(flag_path, 'w', encoding='utf-8', newline='') as f:
        w = csv.writer(f, delimiter='\t', lineterminator='\n')
        w.writerow(['file', 'key', 'reason'])
        w.writerows(keep + flags)
    total = {x: round(sum(u[x] for u in usage), 4) for x in ('sec', 'in', 'out', 'usd')}
    print(f'{a.csv} {a.model} 검토: {len(todo)}줄, 묶음 {len(usage)}, 합계 {total}, 의심 {len(flags)}줄')


if __name__ == '__main__':
    main()
