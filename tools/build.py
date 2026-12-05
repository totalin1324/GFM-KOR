"""GFM_KOR 모드 빌드: GFM 사본 + tm/ 한글 CSV + 악센트 ASCII화(결정 7) + 디시 폰트·폰트 연결(결정 11).

사용: python3 tools/build.py [출력 폴더, 기본 build/]
결과: <출력>/GFM_KOR/, <출력>/GFM_KOR.mod, <출력>/report.txt. 게임 폴더에는 쓰지 않는다.
"""
import collections
import glob
import os
import re
import shutil
import subprocess
import sys
import zipfile

from loc import GFM, TM, en_hash, first_read, fold, is_blank, ko_decode, ko_encode, read_tm

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DC_ZIP = os.path.join(ROOT, 'sources', 'dc20166_GFM_KO_original_engine.zip')
OUT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, 'build'))
MOD = os.path.join(OUT, 'GFM_KOR')
SRC = os.path.join(GFM, 'GFM')

folded = collections.Counter()   # (원래, 바뀐) → 개수
leftover = collections.Counter()  # 영어 쪽에 남은 비 ASCII 글자
bad = collections.Counter()       # CP949·cp1252 둘 다 안 되는 글자 → '?'
report = []
# 결정 6: 로딩 화면 문구는 exe가 시스템 글꼴로 그려 한글이 깨지므로 tm에 있어도 영어로 둔다
LOADING_EN = {('text.csv', k) for k in (
    'ADAPTING_HISTORY CREATE_WAVES CREATING_BORDERS CREATING_CHKSUM CREATING_PROVINCE CREATING_RIVERS '
    'CREATING_TEXTS CREATING_THE_WORLD INIT_MAP_LOGIC LOADING_DATABASES LOADING_DATABASES2 LOADING_GUI_DEF '
    'LOADING_HISTORY LOADING_MAP_SPRITES LOADING_SOUNDS LOAD_EVENTS LOAD_FLAGS LOAD_GFX MAP_PROPERLY_INIT').split()}
LOADING_EN.add(('darkness.csv', 'EXECUTING_HISTORY'))


def enc(s):
    out = bytearray()
    for ch in s:
        try:
            out += ko_encode(ch)
        except UnicodeEncodeError:
            bad[ch] += 1
            out += b'?'
    return bytes(out)


def english(b):
    """영어로 남는 칸·줄: UTF-8로 읽히면 UTF-8, 아니면 cp1252 (한 파일에 섞인 경우 있음) → 악센트 ASCII화 → CP949 바이트."""
    try:
        s = b.decode('utf-8')
    except UnicodeDecodeError:
        s = b.decode('cp1252', 'replace')
    s = fold(s, folded)
    for ch in s:
        if ord(ch) >= 0x80:
            leftover[ch] += 1
    return enc(s)


# 1. GFM 사본
head = subprocess.run(['git', '-C', GFM, 'rev-parse', '--short=8', 'HEAD'], capture_output=True, text=True).stdout.strip()
dirty = subprocess.run(['git', '-C', GFM, 'status', '--porcelain', 'GFM'], capture_output=True, text=True).stdout
assert not dirty, f'GFM 작업 트리에 변경 있음:\n{dirty}'
shutil.rmtree(MOD, ignore_errors=True)
shutil.copytree(SRC, MOD)
mod = open(os.path.join(GFM, 'GFM.mod'), encoding='ascii').read()
mod = re.sub(r'name = ".*"', 'name = "GFM_KOR"', mod, count=1)
mod = re.sub(r'path = ".*"', 'path = "mod/GFM_KOR"', mod, count=1)
mod = re.sub(r'user_dir = ".*"', 'user_dir = "GFM_KOR"', mod, count=1)
open(os.path.join(OUT, 'GFM_KOR.mod'), 'w', encoding='ascii', newline='').write(mod)
report.append(f'GFM 커밋: {head}')

# 2. localisation: 먼저 읽힌 (파일, 키)의 영어 칸만 바꾼다. 첫 줄·주석·중복 키 줄·나머지 칸은 원래 바이트 그대로
loc_dir = os.path.join(MOD, 'localisation')
files = {n: open(os.path.join(loc_dir, n), 'rb').read() for n in os.listdir(loc_dir) if n.endswith('.csv')}
targets = first_read(files)
tm, hashes = {}, {}
for p in glob.glob(os.path.join(TM, 'localisation', '*.tsv')):
    name = os.path.basename(p)[:-4] + '.csv'
    for r in read_tm(p):
        if (name, r['key']) in LOADING_EN:
            continue
        tm[(name, r['key'])] = r['ko']
        hashes[(name, r['key'])] = r['hash']
missing = [k for k in tm if k not in targets]
assert not missing, f'tm에 있는데 GFM에 없는 (파일, 키): {missing[:5]}'
stale = sum(h != en_hash(targets[k]) for k, h in hashes.items())

count = collections.Counter()
for name, data in files.items():
    lines = data.split(b'\n')
    for i, line in enumerate(lines[1:], 1):
        cr = line.endswith(b'\r')
        body = line[:-1] if cr else line
        if not body or body.startswith(b'#') or b';' not in body:
            continue
        key, rest = body.split(b';', 1)
        k = key.decode('latin-1')
        if (name, k) not in targets or targets[(name, k)] is None:
            continue
        targets[(name, k)] = None  # 같은 파일 안 중복 키: 첫 줄만
        col, sep, tail = rest.partition(b';')
        if (name, k) in tm:
            new = enc(fold(tm[(name, k)], folded))
            count['한글'] += 1
        elif is_blank(col):
            continue
        else:
            new = english(col)
            count['영어 (바뀜)' if new != col else '영어 (그대로)'] += 1
        lines[i] = key + b';' + new + sep + tail + (b'\r' if cr else b'')
    open(os.path.join(loc_dir, name), 'wb').write(b'\n'.join(lines))
report.append(f'CSV {len(files)}개: ' + ', '.join(f'{k} {v}' for k, v in count.most_common()))
report.append(f'변경됨 {stale}줄 (영어가 바뀌었는데 옛 한글 사용 — 0이 아니면 배포 전 5단계 필요)')

# 자기 검사: 빌드한 CSV를 다시 읽어 tm 한글과 같은지
check = first_read({n: open(os.path.join(loc_dir, n), 'rb').read() for n in files})
wrong = [k for k, ko in tm.items() if ko_decode(check[k]) != fold(ko)]
assert not wrong, f'빌드 결과가 tm과 다름: {wrong[:5]}'

# 3. events·decisions: 비 ASCII가 든 파일만 악센트 ASCII화 후 CP949로 (전부 따옴표 문자열·주석 안)
changed = []
for p in glob.glob(os.path.join(MOD, 'events', '*.txt')) + glob.glob(os.path.join(MOD, 'decisions', '*.txt')):
    data = open(p, 'rb').read()
    if not re.search(rb'[\x80-\xff]', data):
        continue
    open(p, 'wb').write(b'\n'.join(english(line) for line in data.split(b'\n')))
    changed.append(os.path.relpath(p, MOD))
report.append(f'events·decisions 악센트 처리: {len(changed)}개 파일')

# 4. 폰트: 디시 폰트 전부 gfx/fonts/로, core.gfx는 bitmapfont 이름 기준으로 디시 폰트를 쓰는 것만 fontname 교체
with zipfile.ZipFile(DC_ZIP) as z:
    dc_fonts = [n for n in z.namelist() if n.startswith('fonts/') and not n.endswith('/')]
    for n in dc_fonts:
        with z.open(n) as f, open(os.path.join(MOD, 'gfx', 'fonts', os.path.basename(n)), 'wb') as o:
            shutil.copyfileobj(f, o)
    dc_gfx = z.read('interface/core.gfx').decode('cp1252')
font_names = {os.path.splitext(os.path.basename(n))[0] for n in dc_fonts}
block = re.compile(r'(bitmapfont\s*=\s*\{\s*name\s*=\s*"([^"]+)"\s*fontname\s*=\s*")([^"]+)(")')
dc_map = {m[2]: m[3] for m in block.finditer(dc_gfx) if m[3] in font_names}
gfx_path = os.path.join(MOD, 'interface', 'core.gfx')
gfx = open(gfx_path, 'rb').read().decode('cp1252')
gfx_new, n_font = block.subn(lambda m: m[1] + dc_map.get(m[2], m[3]) + m[4], gfx)
open(gfx_path, 'wb').write(gfx_new.encode('cp1252'))
n_changed = sum(a != b for a, b in zip(gfx.split('\n'), gfx_new.split('\n')))
report.append(f'폰트: 디시 {len(dc_fonts)}개 파일 복사, core.gfx bitmapfont {n_font}개 중 {n_changed}개 fontname 교체 '
              f'(디시 매핑 {len(dc_map)}개, 현재 GFM에 없는 이름: {sorted(set(dc_map) - set(m[2] for m in block.finditer(gfx)))})')

# 보고
report.append('\n악센트 → ASCII 대응 (원래 → 바뀐: 개수):')
report += [f'  {a} → {b!r}: {n}' for (a, b), n in sorted(folded.items(), key=lambda x: -x[1])]
report.append('\n영어 쪽에 남은 비 ASCII 글자 (CP949로 씀):')
report += [f'  {ch!r} U+{ord(ch):04X}: {n}' for ch, n in leftover.most_common()]
report.append(f'\nCP949·cp1252 모두 불가 → ?: {dict(bad)}')
open(os.path.join(OUT, 'report.txt'), 'w', encoding='utf-8').write('\n'.join(report) + '\n')
print('\n'.join(report))
