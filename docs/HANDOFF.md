# HANDOFF — GFM 한글화

마지막 갱신: 2026-12-06 (세션 12). 상태 요약 `docs/status.md`, 계획·결정 `docs/plan.md`, 5단계 설계 `docs/step5-design.md`. 세션 1~3 상세 기록은 커밋 `da6104a`, 세션 5는 `beb2804`, 세션 6은 `75ebd6f`, 세션 7은 `b3cfc5c`, 세션 8은 `4f50006`, 세션 9는 `8fa33ea`, 세션 10은 `29ec15a`, 세션 11은 `1edbcbb`의 이 파일.

## 작업 기준
- GFM 원본 작업 기준 커밋: **`13d3b4df`**. 원격 새 커밋은 `e6437382`·`9a35e18e`(합치면 변경 없음)뿐. pull 안 함
- "가져옴" 원문 해시 기준: `a18eb5f4` (2026-05-28)

## 하던 일 (세션 12)
- 나라·형용사·정당 이름 판정(`tools/country_names.py`) 세 번 돌림. 저장소 반영은 **아직 안 함**
  - 세션 11 결과는 지워진 게 아니라 아직 돌던 중이었음(결과는 끝날 때 한 번에 씀) → 같은 판정을 한 번 더 돌림(낭비)
  - 키 고르기 고침: 키 모양만 보던 방식은 디시전 제목·화면 문구 약 900개를 나라 이름으로 섞고 정당 `_2` 키를 놓침 → 게임이 실제로 찾는 키만(TAG·TAG_<정부형태>, _ADJ, 나라 파일 party name, countries.txt 653개 태그)
  - 원칙(사용자 결정)을 규칙에 넣고 다시 돌림: 상아 해안, 정당 이름 원칙(status 확정 2026-12-06), 현지어·당시 이름, 중국 한자음·일본 소리
  - 바뀐 줄 전부 읽고 손 수정 약 40줄(NEPU "원소" 오역, Ming→"명령"→명나라령, 급진주의파→급진파 등)
  - **최종 제안 `sources/countries_final.tsv`**(5,623행 중 2,200 변경). `sources/`는 git 제외지만 지워지지 않음. 중간 결과 `countries_prev/countries/countries2/countries3_nf.tsv`
- 외교 창 제목 3개: 문장 조각 아님. 대신 같은 버튼 이름이 창마다 다름(통일 제안, 답 대기)
- `fab6053`: `country_names.py`(키 고르기·규칙), status·HANDOFF 갱신

## 막힌 곳
- 디시 키 대소문자 구분(43개 그룹), 세션 3 튕김 원인, 로비 `?플레이어?` 원인 미확인
- 디시 키 1,154개가 `a18eb5f4`에 없음 → 해시 기준이 정확하지 않을 수 있음
- `country_names.py`는 같은 영어를 한 번만 판정 → 나라마다 뜻이 다른 이름(Indian)은 반영 후 손 수정
- 손 수정은 `countries_final.tsv`에만 있음(스크립트 없음). 다시 판정하면 손 수정을 다시 해야 함
- 함정: CP949는 `ko_decode` 사용 / `import_dc.py` 재실행 시 손 수정·기계 번역 줄이 디시 값으로 돌아감 / `review.py`는 파일의 `기계` 줄 전부를 다시 검토
- 함정: 백그라운드 판정 결과 파일이 없으면 "지워짐"으로 단정하지 말고 프로세스가 도는지 먼저 확인

## 답 안 한 질문
- **나라 이름 제안 전체 반영 확인**(2,200줄, 원칙대로 낯선 것: Chosen→조센, Aomen→오문, Xianggang→향항, Serra Leoa→세하레오아, Corse→코르스, Korean→조선령)
- Kuomintang Sun → "국민당 쑨" 그대로? "국민당 손문파"?
- Dashnaktsutiunk → "연맹"(뜻) 그대로? 소리대로 "다시나크추티운"?
- 모데나 "Modena-Reggio" → "모데나-레조"
- 지방 이름 약 4천 줄 전체를 주 이름 원칙으로 판정할지(49개 당시 이름·비용로마 등 해결, 1시간 남짓)
- 외교 버튼 이름 통일(예: "발언력 확대", "전시 보조금 중지")
- 검토 세션 분리 / 배포 방식(패처 vs 완성본) / 반자동 게임 확인(로그 읽기·스크린샷) — 설명함, 선택 대기
- 미확인 게임 화면: 원장(L 키 또는 미니맵 옆 버튼)

## 바로 다음 할 일
- 시작 시 GFM 원격 새 커밋 확인·보고
- **나라 이름 제안 확인 받기 → 반영**: 위 질문 답을 `sources/countries_final.tsv`에 고침 → `python3 tools/country_names.py --apply sources/countries_final.tsv` → 형용사 Indian 손 수정(`CHE_ADJ`·`INL_ADJ` 인디언령 `검수`, `HND_ADJ` 인도령 유지) → `python3 tools/build.py` → 게임 `mod/GFM_KOR` 덮어쓰기 허락(조선 주 4개도 함께 들어감)
- 추천 effort: **medium**
- 그 뒤: 지방 이름 전체 판정(답 받으면), 지방·주 이름 바꾸기 저장 형식·빌드 설계, 6단계(스크립트 문장 추출)

## 참고
- 폴더: 프로젝트 `~/projects/GFM-KOR`(`sources/` git 제외), GFM 원본 `~/projects/Greater-Flavor-Mod`, 게임 `/mnt/c/Program Files (x86)/Victotria II`(철자 그대로), 시험 모드 `mod/GFM_KO_TEST`(런처 이름 "GFM KO Test"), 한글판 `mod/GFM_KOR`(빌드 후 `rsync -a --delete --checksum build/GFM_KOR/`로 덮어씀 + `build/GFM_KOR.mod` 복사), 로그 `.../Paradox Interactive/Victoria II/<GFM_KO_TEST|GFM_KOR>/logs/`
- 번역: `python3 tools/translate.py <CSV> --model opus` (저장소에 없는 줄·영어 바뀐 줄만 번역, status `기계`), 2차 검토 `python3 tools/review.py <CSV>`
- 이름 판정: 지방 `tools/prov_names.py`, 주 `--states`, 나라·정당 `tools/country_names.py`. 모두 제안 파일 → 사용자 확인 → `--apply`
- 손으로 고친 줄은 status `검수`(review.py·country_names.py `--apply` 대상에서 빠짐)
- 용어집 다시 만들기: `glossary/vanilla.tsv` 지우고 `cd tools && python3 glossary.py` (손 검수 줄 미리 빼 두고 다시 적용)
- 게임 `mod/GFM`(원본 사본)은 건드리지 않음. 게임 폴더에 쓰기 전 사용자 확인
