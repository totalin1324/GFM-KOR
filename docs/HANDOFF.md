# HANDOFF — GFM 한글화

마지막 갱신: 2026-12-09 (세션 13). 상태 요약 `docs/status.md`, 계획·결정 `docs/plan.md`, 5단계 설계 `docs/step5-design.md`. 세션 1~3 상세 기록은 커밋 `da6104a`, 세션 5는 `beb2804`, 세션 6은 `75ebd6f`, 세션 7은 `b3cfc5c`, 세션 8은 `4f50006`, 세션 9는 `8fa33ea`, 세션 10은 `29ec15a`, 세션 11은 `1edbcbb`, 세션 12는 `a98a472`의 이 파일.

## 작업 기준
- GFM 원본 작업 기준 커밋: **`13d3b4df`**. 원격 새 커밋 19개(`e810d066`까지, 52파일, 번역 CSV 6개에서 영어 21줄 추가·변경, 이벤트 9·디시전 8파일). **pull 안 함**
- "가져옴" 원문 해시 기준: `a18eb5f4` (2026-05-28)

## 하던 일 (세션 13)
- 나라·형용사·정당 이름 판정 반영 끝: 사용자 답 반영 후 `country_names.py --apply` → 저장소 3,877줄(2,200건) `기계`
  - 사용자 결정: 조센(일본 자치령이므로 맞음) 등 낯선 이름 6개 제안대로, Kuomintang Sun→국민당 손문파, Dashnaktsutiunk→아르메니아 혁명 연맹, 모데나-레조
  - 손 수정 `검수` 4줄: `KMT_liberal_2`, `ARM_socialist_2`, `CHE_ADJ`·`INL_ADJ` 인디언령 (`HND_ADJ` 인도령 유지)
  - 건너뜀 1줄: `IVC_radical` 기존 `검수` "급진 상아 해안" 유지(판정 제안이 "URDIESCI"로 이상)
  - 고치기 전 제안 파일 `sources/countries_final.before_s13.tsv`
- 빌드 통과(한글 65,281줄, 변경됨 0) → 게임 `mod/GFM_KOR` 덮어씀(내용 비교 일치, 권한 표시만 다름). 조선 주 4개·주 이름도 이번에 함께 들어감
- 커밋 `81a932e`(저장소 반영)

## 막힌 곳
- 디시 키 대소문자 구분(43개 그룹), 세션 3 튕김 원인, 로비 `?플레이어?` 원인 미확인
- 디시 키 1,154개가 `a18eb5f4`에 없음 → 해시 기준이 정확하지 않을 수 있음
- `country_names.py --apply`는 손 수정 줄도 `기계`로 씀 → `review.py`를 돌리면 이 3,877줄 중 `기계` 줄이 다시 검토 대상이 됨
- 바뀐 3,877줄 중 빌드 결과로 직접 본 것은 6개뿐(조센·국민당 손문파·아르메니아 혁명 연맹·인디언령·인도령·모데나-레조)
- 함정: CP949는 `ko_decode` 사용 / `import_dc.py` 재실행 시 손 수정·기계 번역 줄이 디시 값으로 돌아감 / 백그라운드 판정 결과 파일이 없으면 프로세스가 도는지 먼저 확인

## 답 안 한 질문
- **게임 확인 결과**: 모데나-레조(1836 지도), 조선 주 4개(평안-황해 / 경기-충청-전라 / 함경 / 경상-강원), 바이에른·실론, 체로키 "인디언령"
- GFM 새 커밋 19개 pull (다음 세션 시작 때 허락 받기)
- 지방 이름 약 4천 줄 전체를 주 이름 원칙으로 판정할지(49개 당시 이름·비용로마 등 해결, 1시간 남짓)
- 외교 버튼 이름 통일(예: "발언력 확대" vs "영향력 증가", "전시 보조금" vs "전쟁비용")
- 6단계와 지방·주 이름 바꾸기를 한 번에 설계할지 (제안)
- 검토 세션 분리 / 배포 방식(패처 vs 완성본) / 반자동 게임 확인(로그 읽기·스크린샷) — 선택 대기
- 미확인 게임 화면: 원장(L 키 또는 미니맵 옆 버튼)

## 바로 다음 할 일
- **GFM 새 커밋 19개 pull(사용자 허락) → 8단계 흐름 시험**: 바뀐 영어 21줄만 잡히는지 확인 → `translate.py`로 번역·`review.py` → 빌드 → 게임 덮어쓰기 허락
  - 근거: plan 8단계 확인 방법("최신 커밋으로 재빌드해 변경 줄만 잡히는지"), 6단계 추출 전에 새 이벤트(오스만·그리스)를 포함해야 다시 뽑지 않음
- 추천 effort: **medium**
- 그 뒤: 지방 이름 전체 판정·외교 버튼 통일(답 받으면) → 6단계 + 지방·주 이름 바꾸기 설계(effort high) → 7단계 서브모드 → 9단계 배포
- 남은 양(세션 13 추정, 확인 아님): 분량 약 75~80% 끝, 단계는 0~5 끝, 대략 6~10세션

## 참고
- 폴더: 프로젝트 `~/projects/GFM-KOR`(`sources/` git 제외), GFM 원본 `~/projects/Greater-Flavor-Mod`, 게임 `/mnt/c/Program Files (x86)/Victotria II`(철자 그대로), 시험 모드 `mod/GFM_KO_TEST`(런처 이름 "GFM KO Test"), 한글판 `mod/GFM_KOR`(빌드 후 `rsync -a --delete --checksum build/GFM_KOR/`로 덮어씀 + `build/GFM_KOR.mod` 복사. 덮어쓴 뒤 `--dry-run`은 권한 차이 `.f...p` 때문에 전부 다르게 나옴 → `cmp`로 내용 확인)
- 로그 `.../Paradox Interactive/Victoria II/<GFM_KO_TEST|GFM_KOR>/logs/`
- 번역: `python3 tools/translate.py <CSV> --model opus` (저장소에 없는 줄·영어 바뀐 줄만 번역, status `기계`), 2차 검토 `python3 tools/review.py <CSV>`
- 이름 판정: 지방 `tools/prov_names.py`, 주 `--states`, 나라·정당 `tools/country_names.py`. 모두 제안 파일 → 사용자 확인 → `--apply`
- 손으로 고친 줄은 status `검수`(review.py·`--apply` 대상에서 빠짐)
- 용어집 다시 만들기: `glossary/vanilla.tsv` 지우고 `cd tools && python3 glossary.py` (손 검수 줄 미리 빼 두고 다시 적용)
- 게임 `mod/GFM`(원본 사본)은 건드리지 않음. 게임 폴더에 쓰기 전 사용자 확인
