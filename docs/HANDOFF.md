# HANDOFF — GFM 한글화

마지막 갱신: 2026-12-18 (세션 18). 상태 요약 `docs/status.md`, 계획·결정 `docs/plan.md`, 5단계 설계 `docs/step5-design.md`, 6단계 설계 `docs/step6-design.md`. 세션 1~3 상세 기록은 커밋 `da6104a`, 세션 5는 `beb2804`, 세션 6은 `75ebd6f`, 세션 7은 `b3cfc5c`, 세션 8은 `4f50006`, 세션 9는 `8fa33ea`, 세션 10은 `29ec15a`, 세션 11은 `1edbcbb`, 세션 12는 `a98a472`, 세션 13은 `3ee00f6`, 세션 14는 `d15c2e3`, 세션 15는 `6241a92`, 세션 16은 `e7f2e77`, 세션 17은 `8b69a34`의 이 파일.

## 작업 기준
- GFM 원본 작업 기준 커밋: **`2f90b430`** (세션 18에 pull, 12커밋)
- "가져옴" 원문 해시 기준: `a18eb5f4` (2026-05-28)

## 하던 일 (세션 18) — 커밋 `81dc2c2`, `d6f473c`
- 게임 확인(사용자 스크린샷): 지방 창 "네덜란드령 오리건 / 베이커시티", "러시아령 예카테리노다르" 정상(대체 글자 동작). 이벤트 본문·외교 창 정상. GFM에는 신문 없음
- **이벤트 본문 폰트 키움**(`81dc2c2`): 디시 `vic_18_kor`는 12 크기(`Arial12_kor`와 바이트 같은 파일)라 작았음. `build.py`가 이벤트 창 4개(`event_country/election/major/province_window.gui`)의 `Description` 폰트만 `vic_18_black`→`vic_22_black`(15 크기 `vic_22_kor`, 검은 글씨)으로 바꿈. 같은 폰트를 쓰는 다른 창 39종은 그대로. 긴 이벤트(강제 경작 제도)도 본문 칸 안에 들어감 확인. 날짜("1일 1월")·선택지 버튼은 그대로 두기로
- **GFM `2f90b430` 갱신 반영**(`d6f473c`): 바뀐 영어 22줄 중 20줄 번역(Opus, 7개 파일). 나머지 2줄은 내용 같고 위치만 옮김. 새 줄만 담은 임시 TSV로 2차 검토(Sonnet) → 의심 1줄. 손 수정 `검수`: 메갈리 이데아·그리스 세계(헬레니즘 세계 고침)·이스마일 위르뱅 통일·토로, 영어 띄어쓰기만 바뀐 `treaty_of_kiev_desc`는 옛 번역 복원, 말라야 정당 7개 확정(말레이어 이름은 소리, 약칭 PKMM·PKM·KMM은 정식 이름 뜻)
- 빌드(한글 65,311줄, 변경됨 0) → 게임 `mod/GFM_KOR` 덮어씀(24,150개 `cmp` 일치). 빌드 보고 "영어 (바뀜) 1"은 원래 있던 악센트 변환 줄(갱신 전 3줄)

## 막힌 곳
- 대체 글자 게임 확인 남은 화면: 툴팁(event 32513·44123, 디시전 "파티고르스크"), 지도 "베르디안스크", 디시전 창·원장
- 새로 생긴 이벤트·디시전의 스크립트 본문(event 801134~801138, 알제리·그리스 계획 등)은 6단계 문장 번역 전이라 영어
- 디시 줄 일부만 번역된 것: `COLONIZE_LIFE_RATING`(뒤 문장 영어), `REMOVE_TECHNOLOGYVIEW_RESEARCH_TOOLTIP`(둘째 문장 빠짐)
- `event 566777744`는 원본 GFM에서도 콘솔로 부르면 튕김. 이름 확인에 쓰지 말 것
- 남은 드문 글자 7줄: 결정 15의 깨진 6줄 + `square_set_timbering_desc`("rock뾦n")
- 이전부터: 키 1만 개 이상 든 CSV 게임 확인(문장 번역 뒤), 디시 키 대소문자(43개 그룹), 로비 `?플레이어?`

## 답 안 한 질문
- 게임 확인 남은 것(위 "막힌 곳" 첫 줄)
- 손질 134줄 목록(세션 17)을 볼지
- Swan River Settlement·Colony 같은 영어 일반 낱말(지금 "스완리버세틀먼트")을 번역할지
- 이전부터: 바이에른·실론, 체로키 "인디언령", 숌부르크 선 디시전, 원장 화면 게임 확인 / 바랴기야령 / "GFM Unofficial Patch" 7단계 포함 / 외교 버튼 이름 통일 / 검토 세션 분리·배포 방식·반자동 게임 확인

## 바로 다음 할 일
- `docs/step6-design.md` 순서 4: `translate.py`에 스크립트 문장 입력 추가(이벤트 단위 묶음, 같은 영어 한 번만) → 파일 1개로 시간·비용 측정
- 추천 effort: **high**

## 참고
- 폴더: 프로젝트 `~/projects/GFM-KOR`(`sources/` git 제외), GFM 원본 `~/projects/Greater-Flavor-Mod`, 게임 `/mnt/c/Program Files (x86)/Victotria II`(철자 그대로), 시험 모드 `mod/GFM_KO_TEST`(런처 "GFM KO Test", 예전 디시 빌드라 이름이 지금과 다름), 한글판 `mod/GFM_KOR`(빌드 후 `rsync -a --delete --checksum build/GFM_KOR/`로 덮어씀 + `build/GFM_KOR.mod` 복사, 확인은 `cmp`)
- 디시 폰트 목록 파일(`.fnt`)은 텍스트(BMFont), `char id`는 유니코드 값, 첫 줄 `size`가 글자 크기. 한자는 들어 있지 않음. 화면 파일의 폰트 이름 → `interface/core.gfx` bitmapfont → 실제 폰트 파일
- 로그 `/mnt/c/Users/jh511/Documents/Paradox Interactive/Victoria II/<GFM_KO_TEST|GFM_KOR>/logs/` (game.log는 CP949)
- 번역: `python3 tools/translate.py <CSV> --model opus`, 2차 검토 `python3 tools/review.py <CSV>` (갱신분만: `--tm <임시> --out <임시>`)
- 이름 판정: 지방 `tools/prov_names.py`(`--states` 주, `--all` 지방 전체 오류 검사), 나라·정당 `tools/country_names.py`, 스크립트 이름 바꾸기 `tools/script_names.py`. 모두 제안 파일 → 사용자 확인 → `--apply`
- 손으로 고친 줄은 status `검수`
- 용어집 다시 만들기: `glossary/vanilla.tsv` 지우고 `cd tools && python3 glossary.py` (손 검수 줄 미리 빼 두고 다시 적용)
- 게임 `mod/GFM`은 건드리지 않음. 게임 폴더에 쓰기 전 사용자 확인
