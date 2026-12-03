"""디시 20166 CSV를 번역 저장소(tm/localisation/*.tsv)에 "가져옴"으로 들여오고 현재 GFM과 대조해 보고.

사용: python3 tools/import_dc.py <디시 localisation 폴더> [기준 커밋 a18eb5f4] [현재 커밋 13d3b4df]
"""
import collections
import os
import sys

from loc import TM, en_hash, entries, first_read, git_files, has_hangul, is_blank, ko_decode, ko_encode, write_tm

dc_dir = sys.argv[1]
base = sys.argv[2] if len(sys.argv) > 2 else 'a18eb5f4'
head = sys.argv[3] if len(sys.argv) > 3 else '13d3b4df'

dc = {n: dict(entries(open(os.path.join(dc_dir, n), 'rb').read())) for n in os.listdir(dc_dir) if n.endswith('.csv')}
dc_keys = collections.defaultdict(set)
for n, d in dc.items():
    for k in d:
        dc_keys[k].add(n)
base_en = {(n, k): en for n, f in git_files(base).items() for k, en in entries(f)}
cur = first_read(git_files(head))

count = collections.Counter()
rows = collections.defaultdict(list)
roundtrip_bad, sect_fixed = [], []
for (name, key), en in cur.items():
    if is_blank(en):
        count['공백(GFM 값 유지)'] += 1
        continue
    ko = dc.get(name, {}).get(key)
    if ko is None:
        count['누락: 다른 디시 파일엔 있음' if dc_keys.get(key) else '누락'] += 1
        continue
    if not has_hangul(ko):
        count['영어: 디시 값이 비어 있음' if is_blank(ko) else '영어'] += 1
        continue
    text = ko_decode(ko)
    if ko_encode(text) != ko:
        alt = b''.join({'§': b'\xa1\xd7', '¤': b'\xa2\xb4'}.get(ch) or ko_encode(ch) for ch in text)
        (sect_fixed if alt == ko else roundtrip_bad).append((name, key))
    b = base_en.get((name, key))
    h = en_hash(b) if b is not None else ''
    count['번역됨' if h == en_hash(en) else '변경됨' if h else '변경됨(기준 커밋에 없던 키)'] += 1
    rows[name].append({'key': key, 'hash': h, 'status': '가져옴', 'source': 'dc20166', 'ko': text})

for name, r in rows.items():
    write_tm(os.path.join(TM, 'localisation', name[:-4] + '.tsv'), r)

print(f'대상 (파일, 키): {len(cur)}  (현재 {head}, 먼저 읽힌 쪽만)')
for k, v in count.most_common():
    print(f'  {k}: {v}')
print(f'저장: {sum(map(len, rows.values()))}줄, {len(rows)}개 파일')
print(f'`§`·`¤`를 CP949 A1D7·A2B4로 쓴 줄(빌드 때 A7·A4로 바뀜): {len(sect_fixed)}')
print(f'왕복 불일치(디시 쪽 깨진 바이트): {len(roundtrip_bad)}', roundtrip_bad)
