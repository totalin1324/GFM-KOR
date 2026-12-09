# HANDOFF — GFM 한글화

마지막 갱신: 2026-12-10 (세션 14). 상태 요약 `docs/status.md`, 계획·결정 `docs/plan.md`, 5단계 설계 `docs/step5-design.md`. 세션 1~3 상세 기록은 커밋 `da6104a`, 세션 5는 `beb2804`, 세션 6은 `75ebd6f`, 세션 7은 `b3cfc5c`, 세션 8은 `4f50006`, 세션 9는 `8fa33ea`, 세션 10은 `29ec15a`, 세션 11은 `1edbcbb`, 세션 12는 `a98a472`, 세션 13은 `3ee00f6`의 이 파일.

## 작업 기준
- GFM 원본 작업 기준 커밋: **`e810d066`** (세션 14 pull). 원격 새 커밋 없음(세션 14 시작 때 확인)
- "가져옴" 원문 해시 기준: `a18eb5f4` (2026-05-28)

## 하던 일 (세션 14)
- **8단계 갱신 흐름 시험 끝**: pull → 번역 대상 20줄만 잡힘(원본 변경 21줄 중 `EVTDESC801130`은 위치만 옮겨 내용 같음) → `translate.py --model opus` 6개 파일 → 2차 검토는 새 20줄만 떼어 `review.py --tm <임시> --out <임시>`로(의심 0) → 빌드 → 게임 `mod/GFM_KOR` 덮어씀(내용 비교 일치)
- 손 수정 `검수` 3줄: `schomburgk_line_title` 숌부르크 선, `SCA_colonial_company_4_ADJ` 바랴기야령, `schomburgk_line_desc` 쇼몽크→숌부르크(사용자 지시)
- 빌드가 멈춘 일: `SCA_colonial_company_4`(+`_ADJ`)가 `00000_Naimakka.csv`→`Colonial_country_names.csv`로 옮겨 가 옛 저장소 줄이 남음 → 손으로 지움
- 커밋 `89b0b11`(갱신 반영), `b1d57fe`(쇼몽크). 빌드는 한글 65,295줄, 변경됨 0
- 게임 폴더는 `89b0b11` 빌드까지 반영. `b1d57fe`(쇼몽크 1줄)는 빌드만 하고 게임 미반영

## 막힌 곳
- 갱신 흐름에 옛 키 정리가 없음: 원본에서 키가 지워지거나 다른 파일로 옮겨 가면 저장소 줄이 남고 `build.py` 검사에서 멈춤(지금은 손으로 지움)
- `review.py`는 파일의 `기계` 줄 전부를 검토 대상으로 잡음 → 갱신분만 보려면 `--tm`·`--out`으로 떼어 돌려야 함
- 이전부터: 디시 키 대소문자 구분(43개 그룹), 세션 3 튕김 원인, 로비 `?플레이어?` 원인 미확인 / 디시 키 1,154개가 `a18eb5f4`에 없음 / `country_names.py --apply`는 손 수정 줄도 `기계`로 씀
- 함정: CP949는 `ko_decode` 사용 / `import_dc.py` 재실행 시 손 수정·기계 번역 줄이 디시 값으로 돌아감 / 백그라운드 판정 결과 파일이 없으면 프로세스가 도는지 먼저 확인

## 답 안 한 질문
- **게임 확인 결과**: 모데나-레조(1836 지도), 조선 주 4개, 바이에른·실론, 체로키 "인디언령", 숌부르크 선 디시전, 크림 전쟁 이름
- 바랴기야령(새 스칸디나비아 식민지 형용사, 제가 "~령" 관례로 고침) 괜찮은지
- 새 서브모드 "GFM Unofficial Patch"(`GFM Patch v3.05`, 번역 약 35줄)를 7단계에 넣을지
- 쇼몽크 수정 빌드(`b1d57fe`)를 게임에 덮어쓸지
- 지방 이름 약 4천 줄 전체를 주 이름 원칙으로 판정할지(1시간 남짓)
- 외교 버튼 이름 통일(예: "발언력 확대" vs "영향력 증가", "전시 보조금" vs "전쟁비용")
- 6단계와 지방·주 이름 바꾸기를 한 번에 설계할지 (제안)
- 검토 세션 분리 / 배포 방식(패처 vs 완성본) / 반자동 게임 확인(로그 읽기·스크린샷) — 선택 대기
- 미확인 게임 화면: 원장(L 키 또는 미니맵 옆 버튼)

## 바로 다음 할 일
- **6단계 설계**: 스크립트 문장(이벤트·디시전) 추출 → ASCII 키 + CSV. 지방·주 이름 바꾸기와 한 번에 설계할지 답을 먼저 받음. 원본이 최신(`e810d066`)이라 지금 추출해도 다시 뽑을 일 없음
- 추천 effort: **high**
- 시작 전 위 질문(게임 확인·바랴기야령·새 서브모드) 답 받기
- 남은 양(세션 13 추정, 확인 아님): 분량 약 75~80% 끝, 단계는 0~5·8 시험 끝, 대략 6~10세션

## 참고
- 폴더: 프로젝트 `~/projects/GFM-KOR`(`sources/` git 제외), GFM 원본 `~/projects/Greater-Flavor-Mod`, 게임 `/mnt/c/Program Files (x86)/Victotria II`(철자 그대로), 시험 모드 `mod/GFM_KO_TEST`(런처 이름 "GFM KO Test"), 한글판 `mod/GFM_KOR`(빌드 후 `rsync -a --delete --checksum build/GFM_KOR/`로 덮어씀 + `build/GFM_KOR.mod` 복사. 덮어쓴 뒤 `--dry-run`은 권한 차이 `.f...p` 때문에 전부 다르게 나옴 → `cmp`로 내용 확인)
- 로그 `.../Paradox Interactive/Victoria II/<GFM_KO_TEST|GFM_KOR>/logs/`
- 번역: `python3 tools/translate.py <CSV> --model opus` (저장소에 없는 줄·영어 바뀐 줄만 번역, status `기계`), 2차 검토 `python3 tools/review.py <CSV>`
- 이름 판정: 지방 `tools/prov_names.py`, 주 `--states`, 나라·정당 `tools/country_names.py`. 모두 제안 파일 → 사용자 확인 → `--apply`
- 손으로 고친 줄은 status `검수`(review.py·`--apply` 대상에서 빠짐)
- 용어집 다시 만들기: `glossary/vanilla.tsv` 지우고 `cd tools && python3 glossary.py` (손 검수 줄 미리 빼 두고 다시 적용)
- 게임 `mod/GFM`(원본 사본)은 건드리지 않음. 게임 폴더에 쓰기 전 사용자 확인
