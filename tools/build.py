"""GFM_KOR 모드 빌드: GFM 사본 + tm/ 한글 CSV + 악센트 ASCII화(결정 7) + 디시 폰트·폰트 연결(결정 11).

사용: python3 tools/build.py [출력 폴더, 기본 build/]
결과: <출력>/GFM_KOR/, <출력>/GFM_KOR.mod, 배포용 얹는 모드 <출력>/GFM_Korean/·.mod·<출력>/GFM Korean <서브모드 이름>/·.mod, 서브모드 사본 <출력>/GFM_KOR <이름>/·.mod, <출력>/report.txt. 게임 폴더에는 쓰지 않는다.
"""
import collections
import filecmp
import glob
import os
import re
import shutil
import subprocess
import sys
import zipfile

from loc import GFM, SUBMODS, TM, en_hash, entries, first_read, fold, is_blank, ko_decode, ko_encode, mod_tm, read_tm
from script import targets as script_targets, walk as script_walk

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


# 툴팁·지방 창은 바이트 A3를 지운다(지도는 정상). 뒤 바이트가 A3인 한글 25자는 안 쓰는 한자 자리(CA A1~)로 쓰고
# 폰트에서 그 자리에 같은 그림을 잇는다 (세션 17 게임 확인: 툴팁·지방 창·지도 모두 정상)
A3_CHARS = [bytes([lead, 0xA3]).decode('cp949') for lead in range(0xB0, 0xC9)]
ALIAS = dict(zip(A3_CHARS, [bytes([0xCA, t]) for t in range(0xA1, 0xFF) if t != 0xA3]))
UNALIAS = str.maketrans({b.decode('cp949'): ch for ch, b in ALIAS.items()})
assert len(ALIAS) == 25 and all(0xA3 not in b for b in ALIAS.values())


def enc(s):
    out = bytearray()
    for ch in s:
        if ch in ALIAS:
            out += ALIAS[ch]
            continue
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
dirty = subprocess.run(['git', '-C', GFM, 'status', '--porcelain', 'GFM', *SUBMODS], capture_output=True, text=True).stdout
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
def localisation(root, tm_root, label=''):
    """root/localisation CSV에 tm_root/localisation 번역을 넣는다. 돌려줌: 다시 읽은 {(파일, 키): 바이트}"""
    loc_dir = os.path.join(root, 'localisation')
    files = {n: open(os.path.join(loc_dir, n), 'rb').read() for n in os.listdir(loc_dir) if n.endswith('.csv')}
    targets = first_read(files)
    tm, hashes = {}, {}
    for p in glob.glob(os.path.join(tm_root, 'localisation', '*.tsv')):
        name = os.path.basename(p)[:-4] + '.csv'
        for r in read_tm(p):
            if (name, r['key']) in LOADING_EN:
                continue
            tm[(name, r['key'])] = r['ko']
            hashes[(name, r['key'])] = r['hash']
    assert not [k for k, ko in tm.items() if '~' in ko], '한글에 ~ (게임이 거기서 문장을 끊음, 세션 28)'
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
    report.append(f'{label}CSV {len(files)}개: ' + ', '.join(f'{k} {v}' for k, v in count.most_common()))
    report.append(f'{label}변경됨 {stale}줄 (영어가 바뀌었는데 옛 한글 사용 — 0이 아니면 배포 전 5단계 필요)')

    # 자기 검사: 빌드한 CSV를 다시 읽어 tm 한글과 같은지
    check = first_read({n: open(os.path.join(loc_dir, n), 'rb').read() for n in files})
    wrong = [k for k, ko in tm.items() if ko_decode(check[k]).translate(UNALIAS) != fold(ko)]
    assert not wrong, f'빌드 결과가 tm과 다름: {wrong[:5]}'
    return check


check = localisation(MOD, TM)
loc_dir = os.path.join(MOD, 'localisation')

# 3. events·decisions (6단계, docs/step6-design.md): 저장소 번역이 있고 해시가 맞는 곳만 바꾼다
#    문장 → 새 ASCII 키 + 한글은 새 CSV / 지방·주 이름 → CP949 한글 직접. 나머지는 비 ASCII가 든 파일만 악센트 ASCII화
def plain(b):
    return b'\n'.join(english(line) for line in b.split(b'\n'))


loc_keys = {k.lower() for _, k in check}


def scripts(root, tm_root, csv_name, prefix):
    """root(사본 폴더)의 events·decisions를 tm_root 저장소 번역으로 바꾸고, 문장 한글은 root/localisation/csv_name에 새 키로.
    돌려줌: (다시 쓴 파일 수, 필드별 개수, 새 CSV 키들)"""
    script_tm = {(folder, os.path.basename(p)[:-4] + '.txt'): {r['key']: r for r in read_tm(p)}
                 for folder in ('events', 'decisions') for p in glob.glob(os.path.join(tm_root, folder, '*.tsv'))}
    assert not [k for rows in script_tm.values() for k, r in rows.items() if '~' in r['ko']], f'{tm_root} 한글에 ~ (세션 28)'
    found = {}
    for folder in ('events', 'decisions'):
        for p in sorted(glob.glob(os.path.join(root, folder, '*.txt'))):
            data = open(p, 'rb').read()
            found[(folder, os.path.basename(p))] = (p, data, script_targets(data, folder, loc_keys))
    missing = [(f, k) for f, rows in script_tm.items() for k in rows
               if f not in found or k not in {t[0] for t in found[f][2]}]
    assert not missing, f'tm에 있는데 {root} 스크립트에 없는 (파일, 키): {missing[:5]}'
    id_files = collections.defaultdict(set)  # 이벤트 id가 여러 파일에 있으면 CSV 키에 파일 해시를 붙임
    for (folder, name), (_, _, ts) in found.items():
        for key, *_ in ts:
            if folder == 'events':
                id_files[key.split(':')[0]].add(name)

    script_csv, script_ko, scount, changed = [], {}, collections.Counter(), 0
    for (folder, name), (p, data, ts) in found.items():
        rows, out, last = script_tm.get((folder, name), {}), [], 0
        for key, en, s, e in ts:
            r = rows.get(key)
            if not r:
                scount['영어 (번역 없음)'] += 1
                continue
            if r['hash'] != en_hash(en):
                scount['변경됨 (영어 그대로)'] += 1
                continue
            bid, field, n = key.split(':')
            if field in ('prov', 'state'):
                new = enc(fold(r['ko'], folded))
            else:
                ck = f'{prefix}_{re.sub(r"[^A-Za-z0-9]", "_", bid)}_{field[0].upper()}{n}'
                if len(id_files[bid]) > 1:
                    ck += '_' + en_hash(name.encode())[:4]
                assert ';' not in r['ko'] and ck not in script_ko, (name, key)
                script_ko[ck] = r['ko']
                script_csv.append(ck.encode() + b';' + enc(fold(r['ko'], folded)) + b';' * 13)
                new = ck.encode()
            assert b'"' not in new, (name, key)
            out += [plain(data[last:s]), b'"' + new + b'"']
            last = e
            scount[field] += 1
        if not out and not re.search(rb'[\x80-\xff]', data):
            continue
        new_data = b''.join(out) + plain(data[last:])
        # 자기 검사: 바꾼 뒤에도 스크립트 구조(키 순서)가 같음
        assert [x[1] for x in script_walk(data)] == [x[1] for x in script_walk(new_data)], name
        open(p, 'wb').write(new_data)
        changed += 1
    if script_csv:
        csv_dir = os.path.join(root, 'localisation')
        os.makedirs(csv_dir, exist_ok=True)
        csv_path = os.path.join(csv_dir, csv_name)  # 첫 줄은 게임이 무시
        open(csv_path, 'wb').write(b'\n'.join([b'#GFM_KOR script text;' + b';' * 13] + script_csv) + b'\n')
        back = {k: ko_decode(v).translate(UNALIAS) for k, v in entries(open(csv_path, 'rb').read())}
        assert back == {k: fold(v) for k, v in script_ko.items()}, '스크립트 CSV가 tm과 다름'
        assert not {k.lower() for k in back} & loc_keys, '새 키가 GFM 키와 겹침'
    return changed, scount, set(script_ko)


changed, scount, gfm_keys = scripts(MOD, TM, 'gfmkor_script.csv', 'KOE')
# 화면 파일(province_interface.gui)이 키로 찾는데 GFM·바닐라 어디에도 없어 키 글자가 그대로 보이는 것 (세션 16 사용자 확정)
UI_EXTRA = {'Culture': '문화'}
assert not {k.lower() for k in UI_EXTRA} & loc_keys, 'UI_EXTRA 키가 GFM 키와 겹침'
open(os.path.join(loc_dir, 'gfmkor_ui.csv'), 'wb').write(
    b'\n'.join([b'#GFM_KOR ui;' + b';' * 13] + [k.encode() + b';' + enc(v) + b';' * 13 for k, v in UI_EXTRA.items()]) + b'\n')
report.append(f'events·decisions: 다시 쓴 파일 {changed}개, ' + ', '.join(f'{k} {v}' for k, v in scount.most_common()))

# 7단계: 서브모드 사본(결정 4·12). 폴더·.mod·name의 'GFM' → 'GFM_KOR', dependencies → "GFM_KOR".
# 문장 CSV는 서브모드 자기 localisation에 다른 파일 이름·키 머리로(같은 이름이면 GFM_KOR 파일을 덮음)
def mod_file(sub):
    """서브모드 폴더의 .mod. 파일 이름이 폴더와 다를 수 있어 path로 찾는다(GFM Patch v3.05 → GFM Patch v3.0.5.mod)"""
    found = [p for p in glob.glob(os.path.join(GFM, '*.mod')) if f'path = "mod/{sub}"' in open(p, encoding='latin-1').read()]
    assert len(found) == 1, (sub, found)
    return found[0]


for sub, short in SUBMODS.items():
    kor = sub.replace('GFM', 'GFM_KOR', 1)
    dst = os.path.join(OUT, kor)
    shutil.rmtree(dst, ignore_errors=True)
    shutil.copytree(os.path.join(GFM, sub), dst)
    if os.path.isdir(os.path.join(dst, 'localisation')):  # 글 파일이 있는 서브모드(GFM Patch v3.05)
        localisation(dst, mod_tm(sub), f'서브모드 {kor} ')
    m = open(mod_file(sub), encoding='ascii').read()
    m, n1 = re.subn(r'name = "GFM ', 'name = "GFM_KOR ', m, count=1)
    m, n2 = re.subn(r'path = ".*"', f'path = "mod/{kor}"', m, count=1)
    m, n3 = re.subn(r'dependencies = \{ "Greater Flavor Mod" \}', 'dependencies = { "GFM_KOR" }', m)
    assert (n1, n2, n3) == (1, 1, 1), (sub, n1, n2, n3)
    open(os.path.join(OUT, kor + '.mod'), 'w', encoding='ascii', newline='').write(m)
    c, sc, keys = scripts(dst, mod_tm(sub), f'gfmkor_{short.lower()}_script.csv', 'KO' + short)
    assert not {k.lower() for k in keys} & {k.lower() for k in gfm_keys}, sub
    report.append(f'서브모드 {kor}: 다시 쓴 파일 {c}개, ' + ', '.join(f'{k} {v}' for k, v in sc.most_common()))

# 4. 폰트: 디시 폰트 전부 gfx/fonts/로, core.gfx는 bitmapfont 이름 기준으로 디시 폰트를 쓰는 것만 fontname 교체
with zipfile.ZipFile(DC_ZIP) as z:
    dc_fonts = [n for n in z.namelist() if n.startswith('fonts/') and not n.endswith('/')]
    for n in dc_fonts:
        with z.open(n) as f, open(os.path.join(MOD, 'gfx', 'fonts', os.path.basename(n)), 'wb') as o:
            shutil.copyfileobj(f, o)
    dc_gfx = z.read('interface/core.gfx').decode('cp1252')
# 한자 자리(ALIAS)에 원래 한글 글자 줄을 복사해 넣는다. 한글이 든 폰트는 전부 (지도 폰트 mapfont_56 포함)
n_alias = 0
for n in dc_fonts:
    p = os.path.join(MOD, 'gfx', 'fonts', os.path.basename(n))
    if not p.endswith('.fnt'):
        continue
    lines = open(p, 'rb').read().split(b'\n')
    ids = {int(m[1]): i for i, line in enumerate(lines) if (m := re.match(rb'char id=(\d+) ', line))}
    if ord('가') not in ids:
        continue
    adds = []
    for ch, b in ALIAS.items():
        dst = ord(b.decode('cp949'))
        assert ord(ch) in ids and dst not in ids, (n, ch)
        adds.append((dst, re.sub(rb'char id=\d+ ', b'char id=%d ' % dst, lines[ids[ord(ch)]], count=1)))
    for dst, line in sorted(adds, reverse=True):  # id 순서 자리에 끼워 넣기 (뒤에서부터라 앞 위치가 안 밀림)
        lines.insert(min(i for k, i in ids.items() if k > dst), line)
    open(p, 'wb').write(b'\n'.join(lines))
    n_alias += 1
report.append(f'폰트 대체 글자: {n_alias}개 폰트에 {len(ALIAS)}자씩')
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
# 이벤트 창 본문: 디시 vic_18_kor는 12 크기(Arial12_kor와 같은 파일)라 작다 → 15 크기 vic_22_kor를 쓰는 vic_22_black (세션 18 사용자 확정)
desc_font = re.compile(r'(name\s*=\s*"Description"(?:(?!name\s*=).)*?font\s*=\s*")vic_18_black(")', re.I | re.S)
# 이벤트 제목: 한글 old_english_kor는 글자가 칸 맨 위(yoffset 1~2)에서 시작하고 영어(yoffset 7, 더 큼)보다 작아 위로 붙어 보임 → 15 내림 (세션 22)
title_pos = re.compile(r'(name\s*=\s*"Title"\s*position\s*=\s*\{\s*x\s*=\s*-?\d+\s*y\s*=\s*)(-?\d+)', re.I)
for g in ['event_country_window', 'event_election_window', 'event_major_window', 'event_province_window']:
    p = os.path.join(MOD, 'interface', g + '.gui')
    s, n = desc_font.subn(r'\1vic_22_black\2', open(p, 'rb').read().decode('cp1252'))
    assert n == 1, (g, n)
    s, n = title_pos.subn(lambda m: m[1] + str(int(m[2]) + 15), s)
    assert n == 1, (g, n)
    open(p, 'wb').write(s.encode('cp1252'))
report.append('이벤트 본문 폰트: 창 4개 vic_18_black → vic_22_black, 제목 15 내림')

# 9단계: 배포용 얹는 모드(결정 22·25). 빌드한 사본 중 원본과 바이트가 다르거나 새로 생긴 파일만 담는다
def overlay(built, orig, name):
    dst = os.path.join(OUT, name)
    shutil.rmtree(dst, ignore_errors=True)
    n = collections.Counter()
    for d, _, names in os.walk(built):
        for f in names:
            rel = os.path.relpath(os.path.join(d, f), built)
            src = os.path.join(orig, rel)
            if os.path.exists(src) and filecmp.cmp(os.path.join(built, rel), src, shallow=False):
                continue
            os.makedirs(os.path.dirname(os.path.join(dst, rel)), exist_ok=True)
            shutil.copy2(os.path.join(built, rel), os.path.join(dst, rel))
            n[os.path.dirname(rel)] += 1
    report.append(f'배포용 {name}: {sum(n.values())}개 파일 (' + ', '.join(f'{k} {v}' for k, v in sorted(n.items())) + ')')


overlay(MOD, SRC, 'GFM_Korean')
open(os.path.join(OUT, 'GFM_Korean.mod'), 'w', encoding='ascii', newline='').write(
    'name = "GFM Korean"\npath = "mod/GFM_Korean"\ndependencies = { "Greater Flavor Mod" }\n')
# 서브모드 얹는 모드(세션 28): 원본 서브모드와 다른 파일만. 원본·원본 서브모드·GFM Korean 셋에 의존해야 셋을 모두 이김(FF Garcia_FF 시험)
for sub in SUBMODS:
    ko = sub.replace('GFM', 'GFM Korean', 1)
    overlay(os.path.join(OUT, sub.replace('GFM', 'GFM_KOR', 1)), os.path.join(GFM, sub), ko)
    orig_name = re.search(r'name = "(.*)"', open(mod_file(sub), encoding='ascii').read())[1]
    assert orig_name.startswith('GFM '), orig_name
    open(os.path.join(OUT, ko + '.mod'), 'w', encoding='ascii', newline='').write(
        f'name = "{orig_name.replace("GFM", "GFM Korean", 1)}"\npath = "mod/{ko}"\n'
        f'dependencies = {{ "Greater Flavor Mod" "{orig_name}" "GFM Korean" }}\n')

# 보고
report.append('\n악센트 → ASCII 대응 (원래 → 바뀐: 개수):')
report += [f'  {a} → {b!r}: {n}' for (a, b), n in sorted(folded.items(), key=lambda x: -x[1])]
report.append('\n영어 쪽에 남은 비 ASCII 글자 (CP949로 씀):')
report += [f'  {ch!r} U+{ord(ch):04X}: {n}' for ch, n in leftover.most_common()]
report.append(f'\nCP949·cp1252 모두 불가 → ?: {dict(bad)}')
open(os.path.join(OUT, 'report.txt'), 'w', encoding='utf-8').write('\n'.join(report) + '\n')
print('\n'.join(report))
