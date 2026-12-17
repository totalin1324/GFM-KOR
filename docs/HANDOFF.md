# HANDOFF — GFM 한글화

마지막 갱신: 2026-12-18 (세션 19). 상태 요약 `docs/status.md`, 계획·결정 `docs/plan.md`, 5단계 설계 `docs/step5-design.md`, 6단계 설계 `docs/step6-design.md`. 세션 1~3 상세 기록은 커밋 `da6104a`, 세션 5는 `beb2804`, 세션 6은 `75ebd6f`, 세션 7은 `b3cfc5c`, 세션 8은 `4f50006`, 세션 9는 `8fa33ea`, 세션 10은 `29ec15a`, 세션 11은 `1edbcbb`, 세션 12는 `a98a472`, 세션 13은 `3ee00f6`, 세션 14는 `d15c2e3`, 세션 15는 `6241a92`, 세션 16은 `e7f2e77`, 세션 17은 `8b69a34`, 세션 18은 `6319cd4`의 이 파일.

## 작업 기준
- GFM 원본 작업 기준 커밋: **`2f90b430`** (세션 19 시작 때 새 커밋 없음)
- "가져옴" 원문 해시 기준: `a18eb5f4` (2026-05-28)

## 하던 일 (세션 19) — 커밋 `8d46552`
- **`translate.py`에 이벤트 문장 입력**: `events/<파일>.txt`를 주면 제목·설명·선택지를 이벤트 단위로 묶어 번역, 같은 영어는 한 번만, 다른 파일 저장소에 같은 영어가 있으면 재사용(source `reuse`). 가짜 응답 시험: 이벤트가 묶음 사이에서 안 쪼개짐, 중복·재사용 맞음, CSV 쪽 결과는 이전과 바이트 같음
- 번역 규칙 추가(결정 20·21, `docs/plan.md`): 선택지는 반말, 선택지 뒤 색 글씨 효과 안내는 명사형, 중국인 인명은 한자음
- **East Indies 측정**: 191곳(보낸 170줄 6천 자) 1분·$0.20, 자동 검사 의심 0 → 전체 약 1시간·$12 추정. 전부 읽고 22줄 손 수정 `검수`(효과 안내 7, 같은 틀 표현 통일 12, 중국인 이름 3). 빌드 자기 검사 통과(게임 폴더엔 안 씀)
- 스완 리버 식민지·정착지(`tm/decisions/Setup.tsv`, `검수`)
- **전체 이벤트 문장 번역을 백그라운드로 시작**(세션 끝날 때 진행 중): 이벤트 파일 284개를 이름 순으로 차례로 Opus 번역. 로그 `sources/translate_events.log`(파일 하나가 끝나야 줄이 찍힘, 끝나면 `DONE`). 결과는 `tm/events/*.tsv`·`tm/flags.tsv`에 묶음마다 저장되고 **아직 커밋 안 됨**

## 막힌 곳
- 같은 틀 이벤트(이름만 다른 연쇄)가 묶음이 나뉘면 표현이 달라짐(East Indies: 영유권/영유권 주장, 할양/양도). Sitka·Yakutat(전체 문장의 43%, 여러 이벤트 모음)에 "육로가 끊겨…" 같은 틀 문장이 많음 → 2차 검토에서 거를 예정, 방법 미정
- 이미 번역된 CSV 줄의 중국인 이름은 중국어 발음일 수 있음(결정 21은 손대지 않기로)
- 이전부터: 대체 글자 게임 확인 남은 화면(툴팁 event 32513·44123, 디시전 "파티고르스크", 지도 "베르디안스크", 디시전 창·원장), 디시 줄 일부만 번역(`COLONIZE_LIFE_RATING`, `REMOVE_TECHNOLOGYVIEW_RESEARCH_TOOLTIP`), 드문 글자 7줄, 키 1만 개 이상 CSV 게임 확인, 디시 키 대소문자, 로비 `?플레이어?`
- `event 566777744`는 원본 GFM에서도 콘솔로 부르면 튕김. 이름 확인에 쓰지 말 것

## 답 안 한 질문
- 게임 확인 남은 것(사용자: 나중에)
- 손질 134줄 목록(세션 17): 사용자가 직접 확인하기로
- 이전부터(사용자: 나중에): 바이에른·실론, 체로키 "인디언령", 숌부르크 선 디시전, 원장 화면 게임 확인 / 바랴기야령 / "GFM Unofficial Patch" 7단계 포함 / 외교 버튼 이름 통일 / 검토 세션 분리·배포 방식·반자동 게임 확인

## 바로 다음 할 일
- 전체 번역 결과 확인: 로그 끝에 `DONE`이 있는지, `Traceback`이 없는지(실패한 파일은 다시 돌리면 이어감. 프로세스가 아직 돌면 기다림). 개수·비용 집계 → 커밋 → 2차 검토(Sonnet, events 입력은 `review.py`에 아직 없음 → 추가 필요) → 의심 줄 사용자 검수 → 빌드
- 추천 effort: **high**

## 참고
- 폴더: 프로젝트 `~/projects/GFM-KOR`(`sources/` git 제외), GFM 원본 `~/projects/Greater-Flavor-Mod`, 게임 `/mnt/c/Program Files (x86)/Victotria II`(철자 그대로), 시험 모드 `mod/GFM_KO_TEST`(런처 "GFM KO Test", 예전 디시 빌드라 이름이 지금과 다름), 한글판 `mod/GFM_KOR`(빌드 후 `rsync -a --delete --checksum build/GFM_KOR/`로 덮어씀 + `build/GFM_KOR.mod` 복사, 확인은 `cmp`)
- 디시 폰트 목록 파일(`.fnt`)은 텍스트(BMFont), `char id`는 유니코드 값, 첫 줄 `size`가 글자 크기. 한자는 들어 있지 않음. 화면 파일의 폰트 이름 → `interface/core.gfx` bitmapfont → 실제 폰트 파일
- 로그 `/mnt/c/Users/jh511/Documents/Paradox Interactive/Victoria II/<GFM_KO_TEST|GFM_KOR>/logs/` (game.log는 CP949)
- 번역: `python3 tools/translate.py <CSV | events/<파일>.txt> --model opus`(끊겨도 다시 돌리면 이어감), 2차 검토 `python3 tools/review.py <CSV>` (갱신분만: `--tm <임시> --out <임시>`)
- 이름 판정: 지방 `tools/prov_names.py`(`--states` 주, `--all` 지방 전체 오류 검사), 나라·정당 `tools/country_names.py`, 스크립트 이름 바꾸기 `tools/script_names.py`. 모두 제안 파일 → 사용자 확인 → `--apply`
- 손으로 고친 줄은 status `검수`
- 용어집 다시 만들기: `glossary/vanilla.tsv` 지우고 `cd tools && python3 glossary.py` (손 검수 줄 미리 빼 두고 다시 적용)
- 게임 `mod/GFM`은 건드리지 않음. 게임 폴더에 쓰기 전 사용자 확인
