"""6단계: events·decisions 스크립트에서 번역 대상(이벤트 문장, 지방·주 이름 바꾸기)을 찾는다. 설계: docs/step6-design.md

targets(data, folder, loc_keys) → [(key, 영어 바이트, 시작, 끝)]
  key = `<블록 id>:<필드>:<순번>` (필드 title/desc/opt/prov/state), 시작·끝 = 값 토큰(따옴표 포함)의 바이트 위치
"""
import collections
import re

TOK = re.compile(rb'#[^\n]*|"[^"]*"|[{}=]|[^\s{}="#]+')
EVENT = ('country_event', 'province_event')
# CSV에 없는 키 모양 값(예: EVTNAME377903)은 GFM 쪽 누락이라 번역하지 않음
MISSING_KEY = re.compile(rb'[A-Z0-9_]*_[A-Z0-9_]*|EVT[A-Z]*\d+[A-Z]*')


def walk(data):
    """(블록 스택, 키(소문자), 값 바이트(따옴표 뺌), 토큰 시작, 끝). 스택 원소 = [블록 키, {직속 키: 값}]."""
    ts = [m for m in TOK.finditer(data) if not m.group().startswith(b'#')]
    stack, i = [], 0
    while i < len(ts):
        t = ts[i].group()
        if t == b'}':
            if stack:
                stack.pop()
            i += 1
        elif i + 2 < len(ts) and ts[i + 1].group() == b'=':
            k, v = t.decode('latin-1').lower(), ts[i + 2]
            if v.group() == b'{':
                stack.append([k, {}])
            else:
                val = v.group()
                val = val[1:-1] if val.startswith(b'"') else val
                if stack:
                    stack[-1][1].setdefault(k, val)
                yield stack, k, val, v.start(), v.end()
            i += 3
        else:
            if t == b'{':
                stack.append(['', {}])
            i += 1


def targets(data, folder, loc_keys):
    """loc_keys: localisation 키 소문자 집합(값이 키면 대상 아님)."""
    found = []  # (블록 정보 dict 또는 디시전 이름, 필드, 영어, 시작, 끝)
    for stack, k, v, s, e in walk(data):
        if not stack:
            continue
        if k in ('change_province_name', 'change_region_name'):
            block = stack[0][1] if folder == 'events' else (stack[1][0] if len(stack) > 1 else stack[0][0])
            found.append((block, 'prov' if k == 'change_province_name' else 'state', v, s, e))
        elif folder == 'events' and stack[0][0] in EVENT and (
                (k in ('title', 'desc') and len(stack) == 1) or
                (k == 'name' and len(stack) == 2 and stack[1][0] == 'option')):
            if v.decode('latin-1').lower() in loc_keys or MISSING_KEY.fullmatch(v):
                continue
            found.append((stack[0][1], 'opt' if k == 'name' else k, v, s, e))
    out, seq = [], collections.Counter()
    for block, field, v, s, e in found:
        bid = block.get('id', b'?').decode('latin-1') if isinstance(block, dict) else block
        seq[(bid, field)] += 1
        out.append((f'{bid}:{field}:{seq[(bid, field)]}', v, s, e))
    return out


if __name__ == '__main__':  # 자기 검사: GFM 전체 추출 개수 (설계 문서 표와 맞대기)
    import glob
    import os
    from loc import GFM, first_read
    G = os.path.join(GFM, 'GFM')
    loc = os.path.join(G, 'localisation')
    keys = {k.lower() for _, k in first_read({n: open(os.path.join(loc, n), 'rb').read()
                                             for n in os.listdir(loc) if n.endswith('.csv')})}
    count, dup = collections.Counter(), 0
    for folder in ('events', 'decisions'):
        for p in glob.glob(os.path.join(G, folder, '*.txt')):
            ts = targets(open(p, 'rb').read(), folder, keys)
            dup += len(ts) - len({t[0] for t in ts})
            for key, *_ in ts:
                count[key.split(':')[1]] += 1
    print(dict(count), '파일 안 중복 키', dup)
    assert dup == 0
