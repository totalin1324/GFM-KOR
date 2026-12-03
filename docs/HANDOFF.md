# HANDOFF — GFM 한글화

마지막 갱신: 2026-12-04 (세션 9, 번역 도중 중단). 상태 요약 `docs/status.md`, 계획·결정 `docs/plan.md`, 5단계 설계 `docs/step5-design.md`. 세션 1~3 상세 기록은 커밋 `da6104a`, 세션 5는 `beb2804`, 세션 6은 `75ebd6f`, 세션 7은 `b3cfc5c`, 세션 8은 `4f50006`의 이 파일.

## 작업 기준
- GFM 원본 작업 기준 커밋: **`13d3b4df`**. 세션 8 시작 시 원격 새 커밋 없음
- "가져옴" 원문 해시 기준: `a18eb5f4` (2026-05-28)

## 하던 일 (세션 9)
- `4855abd`·`9fc06c5`·`4f50006` push 완료
- `faa7bba`: 2차 검토 `tools/review.py`(Sonnet, 의심 줄만 `tm/flags.tsv`에 `검토: …`). 심은 오류 7개 중 6개 검출(숫자 600→60 놓침), 오탐 0. 번역 모델은 Opus 유지(Fable은 한도 2배 이상, 사용자 동의)
- **CSV 일괄 번역(Opus) + 파일마다 2차 검토: 54개 파일 중 41개 완료 + `PagaesLoc.csv` 번역 완료(검토 전)에서 사용자 요청으로 중단.** 남은 대상 647줄: `event_news.csv` 434, `text.csv` 104, `norway.csv` 45, 그 밖 작은 파일. 지금까지 의심 58줄(`tm/flags.tsv`)
- 이어서 돌리기 (끝난 파일은 대상 0줄이라 건너뜀, 묶음마다 저장되므로 끊겨도 됨):
  ```
  for f in PagaesLoc.csv SarifLocContributions.csv USA_shield_l.csv beta1.csv darkness.csv darkness_3_03.csv event_news.csv housedivided.csv newspaper_text.csv newstext_3_01.csv newtext.csv norway.csv text.csv; do python3 tools/translate.py "$f" --model opus; python3 tools/review.py "$f"; done
  ```
- **번역이 끝난 뒤 할 일 (사용자 승인됨, 이 순서로):**
  1. 용어집 지명 6개 수정(status `검수`): Sahara→사하라, West Sahara→서사하라, Ivory Coast→코트디부아르, Windward Coast→윈드워드 해안, Bayern→바이에른, Port Arthur→충돌(뤼순: 중국 / 포트아서: 태즈메이니아, `tasmania_penal_colony_desc`). 바닐라 한글이 주 이름(동중부사하라=알제리 남부 주 등)이나 다른 곳을 가리켜 문장 번역을 잘못 이끎. Opus 판정: 용어집 지명 3,648개 중 다른 곳 31, 같은 곳 다른 이름 49(묵덴→션양 등, 방침 문제로 보류), 문장에 실제 나오는 건 위 6개
  2. `python3 tools/fix_adj.py --apply`: 디시 번역의 `$X_ADJ$`("프랑스령") 830줄을 `$X$`로. 식민지 이름 앞(콩고·기니·인도 등)은 유지. **translate.py 실행 중엔 금지**(같은 파일을 덮어씀)
  3. 위 6개 지명이 영어에 든 `기계` 줄(약 80줄) 저장소에서 지우고 해당 파일 translate.py → review.py 다시
  4. 의심 줄 사용자 검수, 빌드 후 게임 확인
- 새로 찾음: **주 이름 151곳**이 지방 이름(세션 8, 888곳)과 같은 문제(GFM이 영어를 바꿨는데 한글은 바닐라). 예 ALD_1713 North Sahara→"남중앙사하라". 현지어 표기 변이(Alaska→Alyaska)도 섞여 있어 `prov_names.py` 방식 판정 필요

## 막힌 곳
- 키 대소문자 구분 여부(43개 그룹) 미시험. 진행엔 지장 없음
- 세션 3 튕김 원인, 로비 메시지 `?플레이어?` 원인 미확인
- 디시 키 1,154개가 `a18eb5f4`에 없음 → 해시 기준이 정확하지 않을 수 있음
- 이름 바꾸기 직접 한글은 "시" 한 글자만 확인 (BD 든 118자 전부는 실제 빌드 후 게임에서)
- 함정: 게임 확인 전 로그 폴더로 어떤 모드가 켜졌는지 확인
- 함정: CP949는 `ko_decode` 사용(그냥 `decode('cp949')`는 `§Y`를 한글로 바꿈)
- 함정: 로그 문구 접두 매칭으로 키 찾기 금지. 디시 `text.csv`·`00_GSG_countries.csv`는 줄 단위 바이트 처리
- 함정: `import_dc.py`로 저장소를 다시 들이면 손 수정·기계 번역 줄이 디시 값으로 돌아감
- 함정: 측정 파일은 키 이름이 아니라 실제 번역 대상 줄을 보고 고를 것 (`housedivided.csv`는 대상이 `*`·변수뿐이었음)

## 답 안 한 질문
- 바닐라 지명을 요즘 이름으로 쓴 49개(묵덴→션양, 실론→스리랑카) 그대로 둘지
- 이번 세션 커밋 push 여부
- 외교 창 제목 3개(`발언력이 증대` 등) 조각 여부 보류
- (사용자) GFM_KOR로 `event 184900526` `¤` 아이콘 확인
- 검토 세션 분리 여부 / 배포 방식(패처 vs 완성본, 배포 직전에) / 반자동 게임 확인 시도 여부
- 미확인 게임 화면: 로딩 문구 영어 표시, 원장(ledger)

## 바로 다음 할 일
- 시작 시 GFM 원격 새 커밋 확인·보고
- 위 "이어서 돌리기"로 남은 647줄 번역(약 40분, 백그라운드) → "번역이 끝난 뒤 할 일" 1~3
- 추천 effort: **medium** (정해진 작업 실행)
- 그 뒤: 주 이름 151곳 판정, 지방·주 이름 바꾸기 저장 형식·빌드 설계, `docs/plan.md` 결정 9 문구 갱신

## 참고
- 폴더: 프로젝트 `~/projects/GFM-KOR`(`sources/` git 제외), GFM 원본 `~/projects/Greater-Flavor-Mod`, 게임 `/mnt/c/Program Files (x86)/Victotria II`(철자 그대로), 시험 모드 `mod/GFM_KO_TEST`(런처 이름 "GFM KO Test"), 한글판 `mod/GFM_KOR`(빌드 후 `rsync -a --delete --checksum build/GFM_KOR/`로 덮어씀), 로그 `.../Paradox Interactive/Victoria II/<GFM_KO_TEST|GFM_KOR>/logs/`
- 번역: `python3 tools/translate.py <CSV> --model opus` (저장소에 status `기계`, 의심 줄 `tm/flags.tsv`), 비교용은 `--out <폴더>`
- 시험 요령: 이벤트 제목 바이트는 `game.log`의 이벤트 발생 메시지로 확인 가능(AI 나라에 띄우면 창 없이 기록됨)
- 용어집 다시 만들기: `glossary/vanilla.tsv` 지우고 `cd tools && python3 glossary.py` (지우면 손 검수 4줄 사라짐 — 다시 고칠 것)
- 게임 `mod/GFM`(원본 사본)은 건드리지 않음. 게임 폴더에 쓰기 전 사용자 확인
