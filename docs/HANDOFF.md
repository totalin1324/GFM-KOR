# HANDOFF — GFM 한글화

마지막 갱신: 2026-12-03 (세션 4). 상태 요약 `docs/status.md`, 계획 `docs/plan.md`. 세션 1~3 상세 기록은 커밋 `5237933`의 이 파일.

## 작업 기준 커밋
- **GFM `13d3b4df`** ("A master-only change", 2026-12-03, `git pull`로 받은 최신). 노트북 보고서 기준 `5a686e09`에서 바뀐 것은 `GFM More Cultures/decisions/MC_Setup.txt` 3줄뿐 → 보고서 수치 그대로 유효
- 원문 해시 기준("가져옴"): `a18eb5f4` (2026-05-28). `git fetch --shallow-since=2026-05-01`로 이력 확보(593 커밋), `a18eb5f4`가 `13d3b4df`의 조상임 확인

## 세션 4 (2026-12-03)
- GitHub `totalin1324/GFM-KO`에 origin 추가, `main` push. `laptop` 브랜치(공통 이력 없음)의 보고서만 `docs/laptop-check-2026-12-03.md`로 가져옴(merge 안 함)
- 보고서 반영(plan.md): 저장소 단위 (파일, 키), 해시 기준 `a18eb5f4` + 이후 변경은 "변경됨", 중복 키는 먼저 읽힌 쪽만(정황 근거), localisation replace_path 없음, 0단계 추가 시험 3가지, 파일별 인코딩 판별, 스크립트 문장 13,585건 / 바이트 문제 363줄, 6단계는 사실상 events만, 8단계는 과거→최신 재빌드로 시험
- 0단계 추가 시험 완료 — 결과는 plan.md 0단계 칸. 요점: CSV 키 경유 한글은 `§` 색상 포함 정상, 스크립트 직접 한글은 깨짐(튕김은 재현 안 됨), 중복 키 먼저 읽힌 쪽 우선 + 바이트 순, 게임에 한패 CSV 없음, 악센트 글자 사라짐
- 결정 8~12 확정(plan.md 결정 칸): 저장소에 스크립트 문장도, 스크립트는 기계 번역 후 사용자 검수, 장군·제독 이름 제외, 폰트 연결 0단계 방식, 모드 이름 `GFM_KO`
- 시험 파일 8개는 사용자 지시로 삭제함(세션 3의 `localisation/zz_gfmko_test.csv`는 남김): `events/zz_gfmko_1_accent.txt`, `zz_gfmko_2_korean.txt`, `zz_gfmko_3_color.txt`, `zz_gfmko_4_csv.txt`, `localisation/zz_ord1.csv`, `zzm_ord2.csv`, `zzN_ord3.csv`, `zz_gfmko_test2.csv`

## 하던 일 (세션 3)
- plan.md **0단계 실현 가능성 시험 완료**. 게임 `mod/GFM_KO_TEST` + `GFM_KO_TEST.mod`(런처 이름 "GFM KO Test", user_dir 분리, 약 555MB). 구성: 최신 GFM 사본 + 디시 20166 폰트 전부 + 디시 CSV 110개 + 최신 `core.gfx`에 디시 폰트 매핑만 이름 기준 적용(38개) + 이벤트 `54543342` 키 치환 + `localisation/zz_gfmko_test.csv`
- 시험으로 확인한 사실:
  - 이벤트 스크립트에 CP949 한글 직접 삽입 → 이벤트 로딩 중 튕김 (`setup.log`가 직전 파일에서 끊김)
  - ASCII 키(`GFMKO_TEST_54543342_T/D/A`) + CSV 한글 → 제목·설명·선택지 표시됨
  - CSV 첫 줄은 게임이 무시 → 머리줄 `Key;English;...` 필수
  - 로딩 화면 문구는 exe가 시스템 글꼴로 그려 깨짐(CP949를 GBK로 해석). Windows ACP는 949
  - 이벤트 창·툴팁·디시전·외교 화면 한글 정상, garamond 계열 자리도 문제 없음
  - 게임 폴더에는 한패 DLL만 있고 바닐라 한글 CSV·폰트는 없음
  - 디시 20166 `core.gfx`는 폰트 외(스프라이트 등)도 최신 GFM과 달라 통째로 쓰면 안 됨. `core.gui`는 최신과 동일
- 사용자 결정: 로딩 문구는 영어로 (plan.md 결정 6). 키 20개: `ADAPTING_HISTORY CREATE_WAVES CREATING_BORDERS CREATING_CHKSUM CREATING_PROVINCE CREATING_RIVERS CREATING_TEXTS CREATING_THE_WORLD EXECUTING_HISTORY INIT_MAP_LOGIC LOADING_DATABASES LOADING_DATABASES2 LOADING_GUI_DEF LOADING_HISTORY LOADING_MAP_SPRITES LOADING_SOUNDS LOAD_EVENTS LOAD_FLAGS LOAD_GFX MAP_PROPERLY_INIT` (`text.csv`, `darkness.csv`)
- plan.md 6단계를 "ASCII 새 키 + CSV" 방식으로 수정 (제안, status.md 미정)
- 발견: `CLN`(GFM 정리용 더미 국가)이 "CLN"으로 표시됨. 최신 GFM은 이름 공백, 디시는 "CLN" → 가져오기 때 GFM 공백 값 유지 제안
- 커밋: `5237933` (첫 커밋: .gitignore, plan.md, HANDOFF.md, status.md)

## 막힌 곳
- ~~유캎 바닐라 한패 `.7z` 압축 해제~~ → 사용자가 `sources/Victoria 2 HOD KOR 141211/`에 풀어 둠 (2026-12-03)
- 로딩 문구 키를 "로그 문구 접두 매칭"으로 찾다가 잘린 로그 문자열 때문에 무관한 줄(텍사스 이벤트 등) 수십 개가 영어로 바뀜 → CSV 원복 후 키 명시 목록으로 재적용. 문구 매칭 방식은 쓰지 말 것
- 디시 `text.csv`·`00_GSG_countries.csv`는 CP949로 엄격 디코딩이 안 됨(섞인 바이트) → 파일 단위가 아니라 줄 단위 바이트 처리 필요
- 시험용 조립 스크립트(`overlay.py`, `loading_en.py`)는 세션 scratchpad에만 있음(저장소에 없음, 사라질 수 있음). 내용은 위 사실로 재현 가능

## 답 안 한 질문
- 구현/검토 세션 분리: 검토 세션을 띄울지 (띄우면 이 세션 이름 `gfm-ko-fb`로 SendMessage 연결. 2단계부터 권장)
- 배포 방식: 패처 vs 완성본 (배포 직전에 정하기로 함)
- 미확인 게임 화면: 로딩 문구 영어 표시, 원장(ledger) — 다음 게임 실행 때

## 바로 다음 할 일
- 작업 시작 시 GFM 원격에 새 커밋이 있는지 먼저 확인·보고 (pull은 사용자 확인 후)
- **plan.md 1단계: 번역 저장소** — 저장소 형식(키, 영어 원문 해시, 한글, 상태, 출처) 정하고 디시 20166 CSV를 상태 "가져옴"으로 들여온 뒤 최신 GFM과 키 대조해 번역됨/영어/누락 개수 보고. CSV는 줄 단위 바이트 처리, 머리줄 주의
- 추천 effort: **high** (저장소 형식 설계가 이후 단계 전부에 영향)

## 참고
- 폴더: 프로젝트 `~/projects/GFM-KO`(`sources/`는 git 제외: 디시 20166·20163 zip, 유캎 한패 7z), GFM 원본 `~/projects/Greater-Flavor-Mod`(작업 기준 `13d3b4df`, 2026-05-01 이후 이력), 게임 `/mnt/c/Program Files (x86)/Victotria II`(철자 그대로), 게임 로그 `/mnt/c/Users/jh511/OneDrive/Documents/Paradox Interactive/Victoria II/GFM_KO_TEST/logs/`
- 게임 `mod/GFM`(원본 사본)은 건드리지 않음. 게임 폴더에 쓰기 전 사용자 확인
