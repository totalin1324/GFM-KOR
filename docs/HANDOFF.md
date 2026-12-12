# HANDOFF — GFM 한글화

마지막 갱신: 2026-12-12 (세션 17). 상태 요약 `docs/status.md`, 계획·결정 `docs/plan.md`, 5단계 설계 `docs/step5-design.md`, 6단계 설계 `docs/step6-design.md`. 세션 1~3 상세 기록은 커밋 `da6104a`, 세션 5는 `beb2804`, 세션 6은 `75ebd6f`, 세션 7은 `b3cfc5c`, 세션 8은 `4f50006`, 세션 9는 `8fa33ea`, 세션 10은 `29ec15a`, 세션 11은 `1edbcbb`, 세션 12는 `a98a472`, 세션 13은 `3ee00f6`, 세션 14는 `d15c2e3`, 세션 15는 `6241a92`, 세션 16은 `e7f2e77`의 이 파일.

## 작업 기준
- GFM 원본 작업 기준 커밋: **`711c483e`** (세션 17 시작 때 fetch, 새 커밋 없음)
- "가져옴" 원문 해시 기준: `a18eb5f4` (2026-05-28)

## 하던 일 (세션 17) — 커밋 `53c1bc3`, `9fbb774`
- 세션 16 빌드 게임 확인: 지방 창 "문화", 지도 "도버해협"·"소치"·"올드톈진", event 44123 지도 이름 정상
- **툴팁 숫자 앞뒤 "?"**("생활 등급: ?35?", "지형: ?언덕?", "?33?%의 확률로"): 디시 원본에서 색 표시(`§Y`…`§W`)와 `¤`가 이미 "?"(0x3F)로 깨져 있던 것. 영어 원문 순서대로 716줄 복원. 일괄 588줄(status 유지)과 손질 134줄(`검수`)로 나눔. 손질 134줄에서 함께 고친 것: 질문형 오역 "악명 N을 얻겠습니까?"→"§R악명 N 증가§!", 에너지 증가·감소 뒤바뀜 2줄, `$FROMCOUNTR$$`→`$FROMCOUNTRY_ADJ$`, `¤`+한글은 `¤`를 숫자 앞으로, POP_DAILY_* 줄 끝에 붙은 프랑스어·독일어 칸 제거. 바뀐 줄은 전부 읽음. 스크립트는 scratchpad `fixsect2.py`(일회용, 저장소에 없음)
- **"봉?엘렜" = "베이커시티"**: 툴팁과 지방 창이 바이트 A3를 지워서 생김(르 B8A3·베 BAA3·간·랜 등 25자). 이벤트로 바뀐 이름은 지방 창에서도 깨지고, 지도는 정상. 시험(`mod/GFM_KO_TEST`, event 99990011) 결과:
  - A3 두 번 넣기: 툴팁·지방 창에서 둘 다 지워짐. 지도까지 "베??엘렜"으로 깨짐 → 실패
  - 이름 대신 CSV 키 넣기: 키 글자가 그대로 보임 → 실패
  - **폰트 대체 글자**: 한자 자리 "伽"(CA A1)에 "베" 그림 좌표를 잇기 → 툴팁·지방 창·지도 모두 정상. 지도는 `mapfont_56.fnt`(이름에 kor 없음)에도 넣어야 함
- **결정 19 (사용자 선택 B)**: `build.py`가 모든 한글에서 25자를 CA A1~(CAA3 건너뜀)로 쓰고, 디시 한글 폰트 19개에 그 자리 줄을 추가. 결과물에 A3 글자 0, 대체 약 2만 5천 곳. 폰트 정렬과 좌표 일치를 확인했고, 빌드 자기 검사는 역변환(`UNALIAS`)으로 비교
- 빌드 → 게임 `mod/GFM_KOR` 덮어씀(24,149개 `cmp` 일치). 시험 모드 폰트는 원본으로 되돌림(백업 `sources/font_test_backup_s17/`), 시험 파일 삭제
- 베르디안스크 위치: 러시아 타브리카 주(지방 975, 아조프해 북쪽, 멜리토폴·카호프카 옆)

## 막힌 곳
- 대체 글자의 **게임 확인 전**: 툴팁·지방 창·지도 세 화면만 시험함. 이벤트 본문·디시전 창·원장·신문·외교 화면은 미확인. 어떤 화면에 한자나 "?"가 보이면, 그 화면이 쓰는 폰트에 연결이 빠진 것
- 디시 줄이 일부만 번역된 것(이번에 발견, 그대로 둠): `COLONIZE_LIFE_RATING`(뒤 문장 영어), `REMOVE_TECHNOLOGYVIEW_RESEARCH_TOOLTIP`(둘째 문장 빠짐)
- `event 566777744`는 원본 GFM에서도 콘솔로 부르면 튕김. 이름 확인에 쓰지 말 것
- 남은 드문 글자 7줄: 결정 15의 깨진 6줄 + `square_set_timbering_desc`("rock뾦n")
- 이전부터: 키 1만 개 이상 든 CSV 게임 확인(문장 번역 뒤), 디시 키 대소문자(43개 그룹), 로비 `?플레이어?`

## 답 안 한 질문
- **게임 확인(세션 17 빌드, 런처 "GFM_KOR", 새 게임)**: event 32513 툴팁 "예카테리노다르", event 44123 툴팁 "포틀랜드"·"베이커시티", 디시전 툴팁 "파티고르스크", 타브리카 "베르디안스크"(지방 창·지도), 여러 화면에 "?"나 한자가 없는지, 툴팁 숫자 색("생활 등급: 35")
- 손질 134줄 목록을 볼지 (제안했으나 답 없음)
- Swan River Settlement·Colony 같은 영어 일반 낱말(지금 "스완리버세틀먼트")을 번역할지
- 이전부터: 바이에른·실론, 체로키 "인디언령", 숌부르크 선 디시전, 원장 화면 게임 확인 / 바랴기야령 / "GFM Unofficial Patch" 7단계 포함 / 외교 버튼 이름 통일 / 검토 세션 분리·배포 방식·반자동 게임 확인

## 바로 다음 할 일
- 대체 글자 게임 확인 결과 받기(빠진 폰트가 있으면 `build.py` 폰트 단계에서 보충) → `docs/step6-design.md` 순서 4: `translate.py`에 스크립트 문장 입력 추가(이벤트 단위 묶음, 같은 영어 한 번만) → 파일 1개로 시간·비용 측정
- 추천 effort: **high**

## 참고
- 폴더: 프로젝트 `~/projects/GFM-KOR`(`sources/` git 제외), GFM 원본 `~/projects/Greater-Flavor-Mod`, 게임 `/mnt/c/Program Files (x86)/Victotria II`(철자 그대로), 시험 모드 `mod/GFM_KO_TEST`(런처 "GFM KO Test", 예전 디시 빌드라 이름이 지금과 다름), 한글판 `mod/GFM_KOR`(빌드 후 `rsync -a --delete --checksum build/GFM_KOR/`로 덮어씀 + `build/GFM_KOR.mod` 복사, 확인은 `cmp`)
- 디시 폰트 목록 파일(`.fnt`)은 텍스트(BMFont), `char id`는 유니코드 값. 한자는 들어 있지 않음
- 로그 `/mnt/c/Users/jh511/Documents/Paradox Interactive/Victoria II/<GFM_KO_TEST|GFM_KOR>/logs/` (game.log는 CP949)
- 번역: `python3 tools/translate.py <CSV> --model opus`, 2차 검토 `python3 tools/review.py <CSV>`
- 이름 판정: 지방 `tools/prov_names.py`(`--states` 주, `--all` 지방 전체 오류 검사), 나라·정당 `tools/country_names.py`, 스크립트 이름 바꾸기 `tools/script_names.py`. 모두 제안 파일 → 사용자 확인 → `--apply`
- 손으로 고친 줄은 status `검수`
- 용어집 다시 만들기: `glossary/vanilla.tsv` 지우고 `cd tools && python3 glossary.py` (손 검수 줄 미리 빼 두고 다시 적용)
- 게임 `mod/GFM`은 건드리지 않음. 게임 폴더에 쓰기 전 사용자 확인
