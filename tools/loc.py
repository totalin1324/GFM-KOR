"""GFM localisation CSV 읽기와 번역 저장소(tm/) 공용 함수."""
import csv
import hashlib
import os
import re
import subprocess

GFM = os.path.expanduser('~/projects/Greater-Flavor-Mod')
TM = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'tm')
TM_FIELDS = ['key', 'hash', 'status', 'source', 'ko']
HANGUL = re.compile(rb'[\xb0-\xc8][\xa1-\xfe]')  # KS X 1001 한글 (관대 디코딩 금지)


def git_files(commit, folder='GFM/localisation'):
    """commit의 folder 안 파일 {이름: 바이트}."""
    names = subprocess.run(['git', '-C', GFM, 'ls-tree', '-z', '--name-only', f'{commit}:{folder}'],
                           capture_output=True, check=True).stdout.split(b'\0')
    return {n.decode(): subprocess.run(['git', '-C', GFM, 'show', f'{commit}:{folder}/{n.decode()}'],
                                       capture_output=True, check=True).stdout
            for n in names if n.endswith(b'.csv')}


def entries(data):
    """CSV 바이트 → [(key, 둘째 칸 바이트)]. 첫 줄(게임이 무시)·주석·키 없는 줄 제외. 같은 키는 첫 줄만."""
    out, seen = [], set()
    for line in data.split(b'\n')[1:]:
        line = line.rstrip(b'\r')
        if not line or line.startswith(b'#') or b';' not in line:
            continue
        key, rest = line.split(b';', 1)
        if not key.strip() or key in seen:
            continue
        seen.add(key)
        out.append((key.decode('latin-1'), rest.split(b';', 1)[0]))
    return out


def first_read(files):
    """{파일: 바이트} → {(파일, 키): 영어 바이트}. 중복 키는 파일명 바이트 순으로 먼저 읽힌 쪽만."""
    out, seen = {}, set()
    for name in sorted(files, key=lambda n: n.encode()):
        for key, en in entries(files[name]):
            if key not in seen:
                seen.add(key)
                out[(name, key)] = en
    return out


def en_hash(en):
    return hashlib.sha1(en).hexdigest()[:12]


def is_blank(en):
    return not en.strip()


def has_hangul(b):
    return bool(HANGUL.search(b))


def ko_decode(b):
    """한패 DLL처럼 CP949로 읽는다. `§`(A7)+ASCII는 색상 코드, CP949로 못 읽는 바이트는 cp1252 한 글자."""
    out, i = [], 0
    while i < len(b):
        c = b[i]
        if c < 0x80:
            out.append(chr(c)); i += 1
        elif c == 0xA7 and i + 1 < len(b) and b[i + 1] < 0x80:
            out.append('§'); i += 1
        else:
            try:
                out.append(b[i:i + 2].decode('cp949')); i += 2
            except UnicodeDecodeError:
                out.append(b[i:i + 1].decode('cp1252', 'replace')); i += 1
    return ''.join(out)


def ko_encode(s):
    """ko_decode의 역. `§`는 A7 한 바이트, CP949에 없는 글자는 cp1252."""
    out = bytearray()
    for ch in s:
        if ch == '§':
            out.append(0xA7)
        else:
            try:
                out += ch.encode('cp949')
            except UnicodeEncodeError:
                out += ch.encode('cp1252')
    return bytes(out)


def write_tm(path, rows):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, TM_FIELDS, delimiter='\t', lineterminator='\n')
        w.writeheader()
        w.writerows(rows)


def read_tm(path):
    with open(path, encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t'))
