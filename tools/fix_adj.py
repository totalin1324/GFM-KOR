"""디시 번역(status 가져옴·검수)의 나라 형용사 변수 $X_ADJ$("프랑스령")를 나라 이름 변수 $X$로 바꾼다.
식민지·영토 이름 앞은 그대로 둔다 (프랑스령 콩고). translate.py 실행 중에는 금지(같은 파일을 덮어씀). 규칙은 translate.py RULES의 _ADJ 항목과 같음.

사용: python3 tools/fix_adj.py          # 바뀔 줄 보기
      python3 tools/fix_adj.py --apply  # 저장소에 쓰기
"""
import glob
import os
import re
import sys

from loc import TM, read_tm, write_tm

KEEP = '인도|서인도|동아프리카|인도네시아|팀북투|기니|콩고|피지|소말릴란드'  # 2026-12-04 디시 808줄 뒤 단어 전수 확인
ADJ = re.compile(r'\$([A-Z0-9_]*?)_ADJ\$(?! (?:' + KEEP + '))')


def fix(ko):
    return ADJ.sub(r'$\1$', ko)


def main():
    apply = '--apply' in sys.argv
    lines = 0
    for p in sorted(glob.glob(os.path.join(TM, 'localisation', '*.tsv'))):
        rows, n = read_tm(p), 0
        for r in rows:
            if r['status'] in ('가져옴', '검수') and (new := fix(r['ko'])) != r['ko']:
                if not apply and lines < 15:
                    print(f"{r['key']}\n  {r['ko'][:100]}\n  {new[:100]}")
                r['ko'], n = new, n + 1
        lines += n
        if apply and n:
            write_tm(p, rows)
    print(f'{"바꿈" if apply else "바뀔 줄"}: {lines}')


assert fix('$FROMCOUNTRY_ADJ$ 외교관들') == '$FROMCOUNTRY$ 외교관들'
assert fix('$COUNTRY_ADJ$령 콩고') == '$COUNTRY$령 콩고'
assert fix('$COUNTRY_ADJ$ 콩고와 $COUNTRY_ADJ$ 정부') == '$COUNTRY_ADJ$ 콩고와 $COUNTRY$ 정부'
assert fix('$TAG_0_0_ADJ$ 신문') == '$TAG_0_0$ 신문'
assert fix('$COUNTRY_ADJ$ 인도네시아') == '$COUNTRY_ADJ$ 인도네시아'

if __name__ == '__main__':
    main()
