"""GFM localisation CSV 읽기와 번역 저장소(tm/) 공용 함수."""
import csv
import hashlib
import os
import re
import subprocess
import unicodedata

GFM = os.path.expanduser('~/projects/Greater-Flavor-Mod')
TM = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'tm')
TM_FIELDS = ['key', 'hash', 'status', 'source', 'ko']
HANGUL = re.compile(rb'[\xb0-\xc8][\xa1-\xfe]')  # KS X 1001 한글 (관대 디코딩 금지)
# 7단계: 한글 사본을 함께 만드는 서브모드(GFM 저장소 안 폴더) → 짧은 이름(빌드의 스크립트 CSV 키 머리 KO<짧은 이름>_)
SUBMODS = {'GFM Fantasy Formables': 'FF', 'GFM Fluff Decisions': 'FD', 'GFM Patch v3.05': 'UP'}


def mod_tm(mod):
    """모드 폴더의 저장소 뿌리: GFM 본편은 tm/, 서브모드는 tm/submods/<폴더>/"""
    return TM if mod == 'GFM' else os.path.join(TM, 'submods', mod)


def script_arg(arg):
    """'events/X.txt' 또는 '<서브모드 폴더>/<events|localisation>/X' → (모드 폴더, 폴더, 'X')"""
    *mod, folder, name = arg.split('/')
    assert len(mod) <= 1 and (not mod or mod[0] in SUBMODS), arg
    return (mod[0] if mod else 'GFM'), folder, name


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
    """한패 DLL처럼 CP949로 읽는다. `§`(A7)+ASCII는 색상 코드, `¤`(A4)+ASCII·A7·끝은 화폐 기호,
    CP949로 못 읽는 바이트는 cp1252 한 글자."""
    out, i = [], 0
    while i < len(b):
        c = b[i]
        if c < 0x80:
            out.append(chr(c)); i += 1
        elif c == 0xA7 and i + 1 < len(b) and b[i + 1] < 0x80:
            out.append('§'); i += 1
        elif c == 0xA4 and (i + 1 == len(b) or b[i + 1] < 0x80 or b[i + 1] == 0xA7):
            out.append('¤'); i += 1
        else:
            try:
                out.append(b[i:i + 2].decode('cp949')); i += 2
            except UnicodeDecodeError:
                out.append(b[i:i + 1].decode('cp1252', 'replace')); i += 1
    return ''.join(out)


def ko_encode(s):
    """ko_decode의 역. `§`는 A7, `¤`는 A4 한 바이트(게임 확인: CP949 A2B4 `¤`는 안 보임), CP949에 없는 글자는 cp1252."""
    out = bytearray()
    for ch in s:
        if ch == '§':
            out.append(0xA7)
        elif ch == '¤':
            out.append(0xA4)
        else:
            try:
                out += ch.encode('cp949')
            except UnicodeEncodeError:
                out += ch.encode('cp1252')
    return bytes(out)


# 결정 7: 한패 DLL 아래서 사라지는 라틴 확장 글자·문장 부호를 ASCII로. `§`(색상)·`¤`(화폐)는 그대로.
FOLD = {'ß': 'ss', 'æ': 'ae', 'Æ': 'AE', 'œ': 'oe', 'Œ': 'OE', 'ø': 'o', 'Ø': 'O', 'ð': 'd', 'Ð': 'D',
        'þ': 'th', 'Þ': 'Th', 'ł': 'l', 'Ł': 'L', 'đ': 'd', 'Đ': 'D', 'ı': 'i',
        '–': '-', '—': '-', '‘': "'", '’': "'", '‚': "'", '´': "'", '“': '"', '”': '"', '„': '"',
        '«': '"', '»': '"', '…': '...', '•': '*', '×': 'x', '\xa0': ' ', '¡': '', '¿': '', '¸': '', '¯': '', '¼': '1/4', '½': '1/2', '¾': '3/4'}


def fold(s, seen=None):
    """라틴 악센트 글자와 FOLD 표의 글자를 ASCII로. 한글·한자 등 다른 글자는 그대로. seen: Counter에 (원래, 바뀐) 개수."""
    out = []
    for ch in s:
        r = ch
        if ch in FOLD:
            r = FOLD[ch]
        elif 0x80 <= ord(ch) <= 0x24F and ch not in '§¤':
            base = ''.join(c for c in unicodedata.normalize('NFKD', ch) if ord(c) < 0x80)
            r = base or ch
        if r != ch and seen is not None:
            seen[(ch, r)] += 1
        out.append(r)
    return ''.join(out)


def write_tm(path, rows):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, TM_FIELDS, delimiter='\t', lineterminator='\n')
        w.writeheader()
        w.writerows(rows)


def read_tm(path):
    with open(path, encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t'))
