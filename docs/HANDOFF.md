# HANDOFF — GFM 한글화

마지막 갱신: 2026-12-12 (세션 15). 상태 요약 `docs/status.md`, 계획·결정 `docs/plan.md`, 5단계 설계 `docs/step5-design.md`. 세션 1~3 상세 기록은 커밋 `da6104a`, 세션 5는 `beb2804`, 세션 6은 `75ebd6f`, 세션 7은 `b3cfc5c`, 세션 8은 `4f50006`, 세션 9는 `8fa33ea`, 세션 10은 `29ec15a`, 세션 11은 `1edbcbb`, 세션 12는 `a98a472`, 세션 13은 `3ee00f6`, 세션 14는 `d15c2e3`의 이 파일.

## 작업 기준
- GFM 원본 작업 기준 커밋: **`711c483e`** (세션 15 pull, 2026-12-11 fetch 기준 최신)
- "가져옴" 원문 해시 기준: `a18eb5f4` (2026-05-28)

## 하던 일 (세션 15)
- GFM `711c483e` 갱신 반영: 번역 4줄(루마니아 디시전 2, 러시아-튀르크 전쟁 이름 2 — 원본이 "Crimean War"를 "War of Byzantine Restoration"으로 되돌림 → "비잔티움 복원 전쟁"이라 "크림 전쟁 이름" 게임 확인은 없어짐), 지워진 `please_ask_pagaes_to_rework_the_greek_plan` 옛 줄 삭제. 커밋 `9cdf7c6`
- **6단계 설계 확정** `docs/step6-design.md` (커밋 `fef3fb0`): 이벤트 문장(제목 4,372 / 설명 1,866 / 선택지 8,212곳, 고유 약 8,800) + 지방 이름 바꾸기 6,696 / 주 1,174곳을 한 번에. 결정 17(검수는 2차 검토 의심 줄만), 18(지방 번호는 저장 키에 안 넣음)
- 구현 순서 1~2 진행:
  - `tools/script.py`: 스크립트에서 대상 찾기(`python3 tools/script.py`로 개수 자기 검사 — 설계 표와 일치)
  - `tools/build.py` 3번 단계: `tm/events|decisions/*.tsv` 번역이 있고 해시가 맞는 곳만 치환(문장 → `KOE_...` 키 + `localisation/gfmkor_script.csv`, 이름 → CP949 한글 직접). 자기 검사: 스크립트 구조 동일, CSV 되읽기 = 저장소, 새 키가 GFM 키와 안 겹침
  - 저장소 비었을 때 빌드 결과가 이전 빌드와 바이트 같음 확인(report.txt 문구만 다름)
  - 시험 번역 8줄: `tm/events/VillaOccidentalDispute.tsv`(46631: 제목·설명·선택지·지방 "비야아예스"), `tm/events/1830_GFM_ENG.tsv`(16059235: 제목·선택지·지방 "퍼스"·주 "웨스트레일리아"). status `기계`, source `claude-test`
  - 빌드 → 게임 `mod/GFM_KOR` 덮어씀(내용 비교 일치, 쇼몽크 수정 포함). **사용자 게임 확인 전**

## 막힌 곳
- 키 1만 개 이상 든 CSV 하나가 게임에서 괜찮은지 미확인(시험 키는 5개뿐) → 전체 번역 뒤 확인
- 이전부터: 디시 키 대소문자 구분(43개 그룹), 세션 3 튕김 원인, 로비 `?플레이어?` 원인 미확인 / 디시 키 1,154개가 `a18eb5f4`에 없음 / `country_names.py --apply`는 손 수정 줄도 `기계`로 씀
- 함정: CP949는 `ko_decode` 사용 / `import_dc.py` 재실행 시 손 수정·기계 번역 줄이 디시 값으로 돌아감 / 백그라운드 판정 결과 파일이 없으면 프로세스가 도는지 먼저 확인 / GFM 갱신 뒤 지워지거나 옮겨 간 키는 옛 저장소 줄 삭제

## 답 안 한 질문
- **게임 확인(세션 15 빌드, 런처 "GFM_KOR")**: 콘솔 `event 46631` → 제목·설명·선택지 한글, 선택 후 파라과이·아르헨티나 경계 지방이 "비야아예스" / `event 16059235` → 선택 후 오스트레일리아 서쪽 주 "웨스트레일리아", 지방 "퍼스" 글자 안 깨짐
- 게임 확인(이전): 모데나-레조(1836 지도), 조선 주 4개, 바이에른·실론, 체로키 "인디언령", 숌부르크 선 디시전
- 바랴기야령 괜찮은지 / 새 서브모드 "GFM Unofficial Patch"(약 35줄) 7단계 포함 여부 / 지방 이름 약 4천 줄 주 이름 원칙 재판정 여부 / 외교 버튼 이름 통일("발언력 확대" vs "영향력 증가", "전시 보조금" vs "전쟁비용")
- 검토 세션 분리 / 배포 방식(패처 vs 완성본) / 반자동 게임 확인(로그 읽기·스크린샷) — 선택 대기
- 미확인 게임 화면: 원장(L 키 또는 미니맵 옆 버튼)

## 바로 다음 할 일
- 세션 시작 때 게임 확인 결과 받기. 통과면 `docs/step6-design.md` 순서 3: 이름(되돌리기 1,780곳·기존 지방/주 한글 재사용 → 나머지 고유 약 4,900개 Opus 음역 → 전부 읽기). 실패면 원인부터
- 그 뒤 순서 4: `translate.py`에 스크립트 입력 추가(이벤트 단위 묶음, 같은 영어 한 번만) → 파일 1개로 측정 → 전체(추정 Opus 약 40분·$7)
- 추천 effort: **high**
- 남은 양(감, 확인 아님): 분량 약 80%, 6단계 본작업 2~3세션 포함 5~8세션

## 참고
- 폴더: 프로젝트 `~/projects/GFM-KOR`(`sources/` git 제외), GFM 원본 `~/projects/Greater-Flavor-Mod`, 게임 `/mnt/c/Program Files (x86)/Victotria II`(철자 그대로), 시험 모드 `mod/GFM_KO_TEST`(런처 이름 "GFM KO Test"), 한글판 `mod/GFM_KOR`(빌드 후 `rsync -a --delete --checksum build/GFM_KOR/`로 덮어씀 + `build/GFM_KOR.mod` 복사. 덮어쓴 뒤 `--dry-run`은 권한 차이 `.f...p` 때문에 전부 다르게 나옴 → `cmp`로 내용 확인)
- 로그 `.../Paradox Interactive/Victoria II/<GFM_KO_TEST|GFM_KOR>/logs/`
- 번역: `python3 tools/translate.py <CSV> --model opus` (저장소에 없는 줄·영어 바뀐 줄만 번역, status `기계`), 2차 검토 `python3 tools/review.py <CSV>`
- 이름 판정: 지방 `tools/prov_names.py`, 주 `--states`, 나라·정당 `tools/country_names.py`. 모두 제안 파일 → 사용자 확인 → `--apply`
- 손으로 고친 줄은 status `검수`(review.py·`--apply` 대상에서 빠짐)
- 용어집 다시 만들기: `glossary/vanilla.tsv` 지우고 `cd tools && python3 glossary.py` (손 검수 줄 미리 빼 두고 다시 적용)
- 게임 `mod/GFM`(원본 사본)은 건드리지 않음. 게임 폴더에 쓰기 전 사용자 확인
