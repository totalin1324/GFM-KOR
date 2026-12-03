"""5단계 2차 검토(결정 9 ②): 번역한 모델과 다른 모델이 기계 번역 줄을 읽고 의심 줄만 표시.

사용: python3 tools/review.py <CSV 이름> [--model sonnet] [--tm 번역.tsv] [--out flags.tsv]
  대상은 저장소(또는 --tm)의 status `기계` 줄. 의심 줄은 tm/flags.tsv에 사유 `검토: …`로 (그 파일의 이전 `검토:` 줄은 교체).
  --out 있으면 저장소 flags는 건드리지 않고 그 파일에 쓴다 (측정용).
"""
import argparse
import csv
import os

from loc import GFM, TM, first_read, read_tm
from translate import BATCH_CHARS, BATCH_LINES, call, english, load_glossary, terms_for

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


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('csv')
    ap.add_argument('--model', default='sonnet')
    ap.add_argument('--tm')
    ap.add_argument('--out')
    a = ap.parse_args()

    loc = os.path.join(GFM, 'GFM', 'localisation')
    files = {n: open(os.path.join(loc, n), 'rb').read() for n in os.listdir(loc) if n.endswith('.csv')}
    assert a.csv in files, a.csv
    en = {k: english(v) for (n, k), v in first_read(files).items() if n == a.csv}
    rows = read_tm(a.tm or os.path.join(TM, 'localisation', a.csv[:-4] + '.tsv'))
    todo = {r['key']: {'en': en[r['key']], 'ko': r['ko']} for r in rows if r['status'] == '기계' and r['key'] in en}
    print(f'{a.csv}: 검토 대상 {len(todo)}줄, 모델 {a.model}')

    glossary = load_glossary()
    flags, usage = [], []
    keys = list(todo)
    while keys:
        batch, size = {}, 0
        while keys and len(batch) < BATCH_LINES and (not batch or size + len(todo[keys[0]]['en']) <= BATCH_CHARS):
            k = keys.pop(0)
            batch[k] = todo[k]
            size += len(todo[k]['en'])
        terms = terms_for('\n'.join(v['en'] for v in batch.values()), glossary)
        got, u = call(a.model, batch, terms, RULES)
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
