"""검사가 살아 있는지 증명: 저장소 임시 사본의 번역 한 줄을 일부러 망가뜨리고, 맡은 검사가 그 줄을 잡는지 본다.

사용: python3 .claude/skills/verify/prove.py   (진짜 tm/·build/는 건드리지 않음. 못 잡은 것이 있으면 종료 코드 1)
"""
import os
import re
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
from loc import read_tm, write_tm  # noqa: E402

KEY = 'BUDGET_SLIDER_SOCIAL_SPENDING'  # text.csv의 변수 든 줄
CASES = [  # (망가뜨린 것, 검사, 칸, 바꾸는 법, 로그에 나와야 할 것)
    ('문장에 ~', 'build', 'ko', lambda s: s + '~', '한글에 ~'),
    ('¤ 바로 뒤 한글', 'build', 'ko', lambda s: s + '¤를', 'tm과 다름.*' + KEY),
    ('진짜 줄바꿈', 'build', 'ko', lambda s: s + '\n둘째', 'tm과 다름.*' + KEY),
    ('세미콜론', 'build', 'ko', lambda s: s + ';끝', 'tm과 다름.*' + KEY),
    ('원본에 없는 키', 'build', 'key', lambda s: s + '_X', 'GFM에 없는.*' + KEY + '_X'),
    ('원본 영어가 바뀜', 'build', 'hash', lambda s: '0' * 12, r'^변경됨 1줄'),
    ('한자', 'check_tm', 'ko', lambda s: s + '新', KEY + '\t.*한자'),
    ('폰트에 없는 한글', 'check_tm', 'ko', lambda s: s + '뷁', KEY + '\t.*범위 밖 한글'),
    ('$ 하나 빠짐', 'check_tm', 'ko', lambda s: s.replace('$', '', 1), KEY + r'\t.*\$ 짝'),
    ('$PERC$ 뒤 %', 'check_tm', 'ko', lambda s: s + ' $PERC$%', KEY + r'\t.*\$PERC\$ 뒤 %'),
    ('한글 사이 ?', 'check_tm', 'ko', lambda s: s + ' 퀴?g 카이나르자', KEY + '\t.*깨진 글자'),
    ('깨진 기호 ´', 'check_tm', 'ko', lambda s: s + ' 됐습니´', KEY + '\t.*깨진 글자'),
    ('변수 빠짐', 'check_tm', 'ko', lambda s: re.sub(r'\$\w+\$', '', s), '의심.*' + KEY + r'\t.*변수'),
    ('색상 코드 빠짐', 'check_tm', 'ko', lambda s: s + '§Y', '의심.*' + KEY + r'\t.*색상 코드'),
    # 대조(None): 이 줄이 걸리면 안 됨
    ('안 망가뜨림', 'check_tm', 'ko', lambda s: s, None),
    ('정상 물음표', 'check_tm', 'ko', lambda s: s + ' 정말인가? "그런가?" (왜?)', None),
]


def run(case):
    name, tool, field, change, want = case
    with tempfile.TemporaryDirectory(prefix='gfmkor_prove_') as d:
        for f in ('tools', 'tm'):
            shutil.copytree(os.path.join(ROOT, f), os.path.join(d, f))
        os.symlink(os.path.realpath(os.path.join(ROOT, 'sources')), os.path.join(d, 'sources'))
        p = os.path.join(d, 'tm', 'localisation', 'text.tsv')
        rows = read_tm(p)
        row = next(r for r in rows if r['key'] == KEY)
        row[field] = change(row[field])
        write_tm(p, rows)
        env = dict(os.environ)
        if tool == 'check_tm':  # 사본에는 .git이 없다. build.py에 주면 GFM 저장소 git이 어긋나므로 여기만
            env['GIT_DIR'] = os.path.join(ROOT, '.git')
        r = subprocess.run([sys.executable, os.path.join(d, 'tools', tool + '.py')], capture_output=True, text=True, env=env)
        log = r.stdout + r.stderr
        if want:
            return name, tool, bool(re.search(want, log, re.M)), log
        return name, tool, '줄 중 실패' in log and KEY not in log, log


if __name__ == '__main__':
    with ThreadPoolExecutor(6) as ex:
        results = list(ex.map(run, CASES))
    for (name, tool, ok, log), case in zip(results, CASES):
        good, fail = ('잡음', '못 잡음') if case[4] else ('정상', '오탐')
        print(f'{good if ok else fail}\t{tool}\t{name}')
        if not ok:
            print('   ', '\n    '.join(log.splitlines()[-5:]))
    sys.exit(not all(ok for _, _, ok, _ in results))
