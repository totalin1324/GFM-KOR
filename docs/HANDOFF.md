# HANDOFF — GFM 한글화

마지막 갱신: 2026-12-19 (세션 20). 상태 요약 `docs/status.md`, 계획·결정 `docs/plan.md`, 5단계 설계 `docs/step5-design.md`, 6단계 설계 `docs/step6-design.md`. 세션 1~3 상세 기록은 커밋 `da6104a`, 세션 5는 `beb2804`, 세션 6은 `75ebd6f`, 세션 7은 `b3cfc5c`, 세션 8은 `4f50006`, 세션 9는 `8fa33ea`, 세션 10은 `29ec15a`, 세션 11은 `1edbcbb`, 세션 12는 `a98a472`, 세션 13은 `3ee00f6`, 세션 14는 `d15c2e3`, 세션 15는 `6241a92`, 세션 16은 `e7f2e77`, 세션 17은 `8b69a34`, 세션 18은 `6319cd4`, 세션 19는 `5d83000`의 이 파일.

## 작업 기준
- GFM 원본 작업 기준 커밋: **`d9f9968b`** (세션 20에 `2f90b430`에서 pull)
- "가져옴" 원문 해시 기준: `a18eb5f4` (2026-05-28)

## 하던 일 (세션 20) — 커밋 `ba9d87c`~`0bb5407`
- 세션 19 백그라운드 번역은 22개 파일에서 멈춰 있었음(세션 종료 때 같이 꺼짐, 오류 없음). 1차분 커밋 `ba9d87c`
- **GFM `d9f9968b` 반영**(`cdf76f2`): 번역 3줄(에노시스 달성, 알리 파샤의 유산 제목·설명), 영어 오타만 고쳐진 쿠타이 2줄은 옛 번역 유지, "파샬릭"→"파샬리크"(나라 이름 "스쿠타리 파샬리크"에 맞춤). 디시전 변경은 번역할 글 없음
- **남은 이벤트 전부 번역**: `sources/translate_events.sh`를 `setsid nohup`으로 세션과 떼어 돌림. 208개 파일 14,229곳, 1시간, $12.26(`603d551`)
- **`review.py`에 이벤트 입력**(`2197548`): 이벤트 단위 묶음, 결정 20·21(선택지 반말·효과 안내 명사형·중국인 한자음)은 지적 안 함. 대상 추출은 `translate.event_texts` 공유
- **2차 검토**: 번역과 나란히 `sources/review_events.sh`로 파일별 결과(`sources/review_events/`). 14,402줄 $6.90, 의심 90줄. 자동 검사 101줄과 함께 전부 원문 대조(`0bb5407`)
  - "Overwrite new states" → "새 국가 덮어쓰기" 통일 125줄(원본 스크립트상 새로 생긴 나라까지 덮어씀. 검토 제안 "새 주"는 틀림)
  - 포루투갈→포르투갈 17, 줄룰란드·줄루란드→줄루랜드 13, 뜻 고침 10줄
  - `¤` 바로 뒤 한글 20줄(빌드 자기 검사가 멈춤) → `¤`를 숫자 앞으로 + `translate.py` 규칙에 한 줄 추가
  - 나머지 지적은 오탐(예: "캄차카 빠짐"인데 번역에 있음). `tm/flags.tsv`의 events 줄은 확인 끝나 비움
- 빌드 통과(CSV 한글 65,313줄, 변경됨 0, 스크립트 문장 14,424키, 다시 쓴 스크립트 파일 246개) → 게임 `mod/GFM_KOR` 덮어씀(24,152개 `cmp` 일치)

## 막힌 곳
- 같은 틀 이벤트(이름만 다른 연쇄)가 묶음이 나뉘면 표현이 갈림. 2차 검토는 묶음 안만 보므로 못 잡음. 거르는 방법 미정
- 번역할 글이 없는 이벤트 파일(72개)은 저장소 TSV가 없어 `review.py`가 FileNotFoundError로 끝남(무해, 고치지 않음)
- 이전부터: 대체 글자 게임 확인 남은 화면(툴팁 event 32513·44123, 디시전 "파티고르스크", 지도 "베르디안스크", 디시전 창·원장), 디시 줄 일부만 번역(`COLONIZE_LIFE_RATING`, `REMOVE_TECHNOLOGYVIEW_RESEARCH_TOOLTIP`), 드문 글자, 디시 키 대소문자, 로비 `?플레이어?`
- `event 566777744`는 원본 GFM에서도 콘솔로 부르면 튕김. 이름 확인에 쓰지 말 것

## 답 안 한 질문
- "1835년 부양가"(Bullanga): 스페인어 표기법대로 둠. 검토는 "불랑가" 제안 — 그대로 둘지
- 디시 줄 "줄룰란드-나탈 이름 변경"(`EVTNAME6010`)을 줄루랜드로 맞출지
- 게임 확인 남은 것(사용자: 나중에), 손질 134줄 목록(세션 17, 사용자가 직접 확인)
- 이전부터(사용자: 나중에): 바이에른·실론, 체로키 "인디언령", 숌부르크 선 디시전, 원장 화면 / 바랴기야령 / "GFM Unofficial Patch" 7단계 포함 / 외교 버튼 이름 통일 / 검토 세션 분리·배포 방식·반자동 게임 확인

## 바로 다음 할 일
- **이벤트 한글 게임 확인 부탁 + 같은 틀 문장 통일 검사**: 사용자에게 "GFM_KOR" 새 게임에서 이벤트 몇 개(예: 포르투갈 장밋빛 지도 이벤트 834872321 "¤40000을", V2ME 해체 선택지 "(새 국가 덮어쓰기)", 아무 연쇄 이벤트) 확인 부탁. 그동안 같은 영어 틀(이름·숫자만 다른 문장)끼리 번역 표현이 다른 줄을 찾는 검사 방법을 정해 Sitka·Yakutat부터 돌림
- 추천 effort: **high**

## 참고
- 폴더: 프로젝트 `~/projects/GFM-KOR`(`sources/` git 제외), GFM 원본 `~/projects/Greater-Flavor-Mod`, 게임 `/mnt/c/Program Files (x86)/Victotria II`(철자 그대로), 시험 모드 `mod/GFM_KO_TEST`(런처 "GFM KO Test", 예전 디시 빌드라 이름이 지금과 다름), 한글판 `mod/GFM_KOR`(빌드 후 `rsync -a --delete --checksum build/GFM_KOR/`로 덮어씀 + `build/GFM_KOR.mod` 복사, 확인은 `cmp`)
- 긴 일괄 작업은 `setsid nohup <스크립트> >> sources/<로그> 2>&1 < /dev/null &`로 세션과 떼어 돌림(세션 20). 예: `sources/translate_events.sh`(끝난 파일은 건너뜀, 끝나면 `DONE`), `sources/review_events.sh`(결과 파일이 있으면 건너뜀)
- 디시 폰트 목록 파일(`.fnt`)은 텍스트(BMFont), `char id`는 유니코드 값, 첫 줄 `size`가 글자 크기. 한자는 들어 있지 않음. 화면 파일의 폰트 이름 → `interface/core.gfx` bitmapfont → 실제 폰트 파일
- 로그 `/mnt/c/Users/jh511/Documents/Paradox Interactive/Victoria II/<GFM_KO_TEST|GFM_KOR>/logs/` (game.log는 CP949)
- 번역: `python3 tools/translate.py <CSV | events/<파일>.txt> --model opus`(끊겨도 다시 돌리면 이어감), 2차 검토 `python3 tools/review.py <CSV | events/<파일>.txt>` (갱신분만: `--tm <임시> --out <임시>`)
- 이름 판정: 지방 `tools/prov_names.py`(`--states` 주, `--all` 지방 전체 오류 검사), 나라·정당 `tools/country_names.py`, 스크립트 이름 바꾸기 `tools/script_names.py`. 모두 제안 파일 → 사용자 확인 → `--apply`
- 손으로 고친 줄은 status `검수`
- 용어집 다시 만들기: `glossary/vanilla.tsv` 지우고 `cd tools && python3 glossary.py` (손 검수 줄 미리 빼 두고 다시 적용)
- 게임 `mod/GFM`은 건드리지 않음. 게임 폴더에 쓰기 전 사용자 확인
