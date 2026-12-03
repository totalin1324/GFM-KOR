# GFM-KOR

## 작업 규칙
- 세션 시작 시 `~/projects/Greater-Flavor-Mod`에서 `git fetch` 후 새 커밋 유무를 먼저 보고. pull은 사용자 확인 후
- 게임 폴더(`/mnt/c/Program Files (x86)/Victotria II`, 철자 그대로)에 쓰기 전 반드시 사용자 확인. `mod/GFM`(원본 사본)은 건드리지 않음
- 게임 시험: `zz_` 접두 파일 + 이벤트 id `9999000x`, 사용자가 콘솔 `event <id>`로 확인, 결과 기록 후 삭제
- 한글은 스크립트(events 등)에 직접 넣지 않는다. ASCII 키 + CSV(CP949)만
- CP949 한글 개수를 셀 때 관대 디코딩 금지: `§`+영문자(예: A7 59)가 한글로 잡힘. KS X 1001 범위 `[B0-C8][A1-FE]`로 셀 것
- 중복 키는 파일명 바이트 순으로 먼저 읽힌 쪽이 쓰임
