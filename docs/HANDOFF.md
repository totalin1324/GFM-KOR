# HANDOFF — GFM 한글화

마지막 갱신: 2026-12-03 (세션 5 종료). 상태 요약 `docs/status.md`, 계획·결정 `docs/plan.md`. 세션 1~3 상세 기록은 커밋 `da6104a`의 이 파일.

## 작업 기준
- GFM 원본 작업 기준 커밋: **`13d3b4df`** ("A master-only change", 2026-12-03). 세션 종료 시 원격과 같음 확인
- "가져옴" 원문 해시 기준: `a18eb5f4` (2026-05-28). GFM 저장소에 2026-05-01 이후 이력 있음(593 커밋)

## 하던 일 (세션 5)
- GFM 원격 새 커밋 없음 (`13d3b4df` 그대로)
- **1단계 완료** (`fb827bc`): `tools/loc.py`, `tools/import_dc.py`, `tm/localisation/*.tsv` 102개 62,653줄, 형식 `tm/README.md`
  - 대상 65,884: 번역됨 62,467 / 변경됨 183(+기준에 없던 키 3) / 영어 1,246 / 디시 빈 값 967 / 누락 899(+다른 디시 파일 6) / 공백 113
  - 다시 만들기: 디시 zip을 풀어 `python3 tools/import_dc.py <풀린 폴더>/localisation`
- **2·3단계 완료**: `python3 tools/build.py` → `build/GFM_KOR/`, `build/GFM_KOR.mod`, `build/report.txt` (18초). 게임 `mod/GFM_KOR`에 복사함
  - CSV는 먼저 읽힌 (파일, 키)의 영어 칸만 교체, 영어로 남는 칸·events·decisions는 악센트 ASCII화(칸·줄 단위로 UTF-8 먼저 시도 → cp1252, 섞인 파일 있음)
  - `core.gfx`·폰트는 0단계 시험 모드와 바이트 동일
  - 게임 확인: 한글·악센트 ASCII·`§` 색상 정상. `¤`는 A2 B4가 안 보여 A4로 바꿈(시험 모드에서 A4 정상 확인) → **GFM_KOR에서 `event 184900526` 제목 끝 `¤` 아이콘 재확인 필요**
- 원본 GFM도 이 PC에선 한패 DLL이 걸려 악센트가 빠짐 확인 (결정 7 근거)
- 결정 13~15 확정, 결정 14에 `¤` 추가, 결정 12 이름을 `GFM_KOR`로 변경 (저장소·폴더도 `GFM-KOR`). 게임의 옛 `mod/GFM_KO`는 지움
- 변경됨 186줄은 5단계 전까지 옛 한글 사용 (빌드 보고서에 개수 표시, 0이 아니면 배포 전 5단계 필요)
- 세션 4 기록은 커밋 `6081056`의 이 파일

## 막힌 곳
- 키 대소문자 구분 여부(43개 그룹) 미시험. 1단계는 (파일, 키) 단위라 진행엔 지장 없음
- "시험"이 깨지는 원인(`BD` 바이트를 버리는 이유) 미확인 — 스크립트 직접 한글은 안 쓰기로 해서 추적 안 함
- 세션 3의 튕김(스크립트 직접 한글)은 재현 안 됨. 원인 미확인
- 함정: CP949 관대 디코딩으로 한글 수를 세면 `§Y`(A7 59) 같은 색상 코드가 한글로 잡힘 → KS X 1001 한글 바이트 범위(`[B0-C8][A1-FE]`)로 셀 것
- 디시 키 1,154개가 `a18eb5f4`에 없음 → 해시 기준이 정확하지 않을 수 있음 (확인 안 하고 진행)
- 이벤트 창을 연달아 띄우면 앞 창 제목이 남아 겹쳐 보임(`event 99961`에서 `Usambara Would Cede Tanga` 겹침). 시험 모드에서도 같음 → 빌드 문제 아닌 것으로 봄
- 로비 메시지 `플레이어 ?플레이어?(이)가 게임에 참가했습니다`의 `?` (시험 모드에서도 같음, 원인 미확인)
- 함정: 게임 확인 전 런처에서 어떤 모드가 켜졌는지 로그 폴더(`Documents/Paradox Interactive/Victoria II/<user_dir>/logs`)로 확인. 세션 5에 시험 모드로 잘못 실행한 적 있음
- 함정: CP949 `ko_decode`는 `§`(A7)+ASCII를 색상 코드로 따로 처리. 그냥 `decode('cp949')` 쓰면 `§Y`가 한글로 바뀜
- 함정(세션 3): 로그 문구 접두 매칭으로 키 찾기 금지(무관한 줄이 바뀜). 디시 `text.csv`·`00_GSG_countries.csv`는 줄 단위 바이트 처리 필요

## 답 안 한 질문
- 검토 세션 분리 여부 (2단계부터 권장)
- 배포 방식: 패처 vs 완성본 (배포 직전에 정하기로 함)
- 미확인 게임 화면: 로딩 문구 영어 표시, 원장(ledger)
- 반자동 게임 확인(PowerShell로 실행·캡처·키 입력) 시도 여부 — 사용자 관심 있음, 아직 안 함
- `history`·`common`의 악센트(장군 이름, 문화별 이름 목록)는 당분간 그대로 (사용자: 일단 냅둠)

## 바로 다음 할 일
- 시작 시 GFM 원격 새 커밋 확인·보고
- (사용자) GFM_KOR로 `event 184900526` `¤` 아이콘 확인
- **plan.md 4단계: 용어집** — 바닐라 한패 CSV(`sources/Victoria 2 HOD KOR 141211/mod/Korean/localisation`) ↔ 게임 폴더 영어 CSV를 키로 맞대어 영↔한 쌍 추출 → 사용자 검수
- 추천 effort: **medium**

## 참고
- 폴더: 프로젝트 `~/projects/GFM-KOR`(`sources/` git 제외), GFM 원본 `~/projects/Greater-Flavor-Mod`, 게임 `/mnt/c/Program Files (x86)/Victotria II`(철자 그대로), 시험 모드 `mod/GFM_KO_TEST`, 한글판 `mod/GFM_KOR`(빌드로 덮어씀), 로그 `/mnt/c/Users/jh511/OneDrive/Documents/Paradox Interactive/Victoria II/GFM_KO_TEST/logs/`
- 게임 시험 방식: `zz_` 접두 파일 + 이벤트 id `9999000x`, 사용자가 콘솔 `event <id>`로 확인, 끝나면 삭제
- 게임 `mod/GFM`(원본 사본, 10월 버전)은 건드리지 않음. 게임 폴더에 쓰기 전 사용자 확인
