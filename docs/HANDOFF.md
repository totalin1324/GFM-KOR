# HANDOFF — GFM 한글화

마지막 갱신: 2026-12-20 (세션 28). 상태 요약 `docs/status.md`, 계획·결정 `docs/plan.md`, 5단계 설계 `docs/step5-design.md`, 6단계 설계 `docs/step6-design.md`. 세션 1~3 상세 기록은 커밋 `da6104a`, 세션 5는 `beb2804`, 세션 6은 `75ebd6f`, 세션 7은 `b3cfc5c`, 세션 8은 `4f50006`, 세션 9는 `8fa33ea`, 세션 10은 `29ec15a`, 세션 11은 `1edbcbb`, 세션 12는 `a98a472`, 세션 13은 `3ee00f6`, 세션 14는 `d15c2e3`, 세션 15는 `6241a92`, 세션 16은 `e7f2e77`, 세션 17은 `8b69a34`, 세션 18은 `6319cd4`, 세션 19는 `5d83000`, 세션 20은 `fcacf75`, 세션 21은 `b21de56`, 세션 22는 `fb51766`, 세션 23은 `df58228`, 세션 24는 `14c8494`, 세션 25는 `0535de1`, 세션 26은 `cf4ee03`, 세션 27은 `826df75`의 이 파일.

## 작업 기준
- GFM 원본 작업 기준 커밋: **`20497340`** (세션 28 pull, 옛 기준 `fc9cd794`)
- "가져옴" 원문 해시 기준: `a18eb5f4` (2026-05-28)

## 하던 일 (세션 28: 배포용 모드 게임 확인, 첫 실제 갱신, 서브모드 얹는 모드)
- "Greater Flavor Mod" + "GFM Korean" 게임 확인: 메뉴 한글, event 49510 선택지, 44123 지명 정상. 세이브는 원본과 같은 `Victoria II/GFM/save games` → **결정 26** 이대로 둠(`user_dir` 안 넣음) `1cdbb4f`
- 게임에서 찾아 고침 `2883a00`·`40c0f23`: 이벤트 설명이 `~`에서 끊김 → 저장소 `~` 80줄 `-`로 + `build.py`가 한글에 `~` 있으면 멈춤(CLAUDE.md 규칙 추가) / `$PERC$` 뒤 % 중복 4줄 / 효과 어순 "생활등급: 증가 15합니다" 3줄 / 저장 창 문구가 입력칸과 겹침 → "저장할 파일 이름:" / 44123 "화물 기차"·"마차 종대" → "포장마차 행렬". 모두 게임 확인됨
- GFM `20497340` pull → 갱신 절차(`docs/plan.md`)를 처음 실제로 돌림: `PagaesLoc.csv` 시베리아 디시전 2줄 Opus 번역, Sonnet 검토 의심 0, 지울 줄 0 `2883a00`
- 서브모드 얹는 모드 불러오는 순서 시험 성공 `1e331a3`: 원본·원본 서브모드·GFM Korean 셋에 의존하면 셋 모두를 이김(FF event 4207053 선택지 "완벽하다."로 판별). **결정 27** `424f7ae`: `build.py`가 "GFM Korean Fantasy Formables Submod"(20개)·"GFM Korean Fluff Decisions Submod"(15개)도 만듦. 이벤트 6개 게임 확인 `cc125e4`
- 디시전 설명 파란 글씨 8줄(디시전 창에서 잘리고 어두운 설명 창에선 안 보임, 원본도 같음): 사용자 판단으로 그대로 둠 `80ba5da`
- 범위·조건 툴팁 문구 5줄(디시 오역: "임의 지역"·"앞으로"·조건을 효과로 옮긴 줄 등) 고침 `dab86b0` + 필리핀 정복(FF 멕시코 디시전) 툴팁 3줄(악명 어순, "임의 코어 지역은 앞으로", 없는 "전역") `8028d2b`, **게임 확인 아직**
- 서브모드 디시전 창 확인됨: FF 멕시코 "필리핀 정복", Fluff 영국 "프랭클린 탐험대"
- 게임 `mod/` 여섯 폴더 모두 빌드와 일치. 게임의 원본 서브모드 사본 `mod/GFM Fantasy Formables`·`mod/GFM Fluff Decisions`를 `20497340`으로 덮어씀(사용자 허락, 백업 안 함, 69·57개 `cmp` 일치) `7f8aff5`
- CLAUDE.md 규칙 추가: `~` 금지, 원본 서브모드 사본도 `cmp`, 이긴 쪽은 판마다 다른 글로 가림, `$PERC$` %, 툴팁 엔진 문구 오역 `2883a00`·`7f8aff5`

## 막힌 곳
- 툴팁에서 "…모든 인구는 다음 효과를 받습니다" 다음 줄에 `:`만 따로 찍힘. 출처 모름 → `ALL_POPS_IN_THAT` 끝 줄바꿈을 빼 봄(게임 확인 대기, `::`로 겹치면 문구 끝 `:` 뺌)
- event 32513 툴팁 "시야젠"이 "젠??"으로 보임. 빌드 바이트 정상 — "GFM KO Test"로 원래 문제인지 확인 대기
- 이전부터: 지방 이벤트 콘솔 실행 시 `$PROVINCENAME$` 빈칸(정상), `event 566777744` 원본에서도 튕김

## 답 안 한 질문
- 게임 확인 부탁: 필리핀 정복 툴팁(Fantasy Formables 켜고 멕시코, 노말엔 없음)("악명이 15.00 증가합니다", "(필리핀): 모든 코어 지역: 멕시코이(가) 코어를 얻습니다"), 아메리칸 프론티어 디시전 툴팁("다음 [조건]에 맞는 모든 지방: / 해당 지방: 리오로호 / [효과]:"), event 44123(노말)·4207053(FF) 툴팁 `:` 줄
- event 123615 선택지 "세력권 국가의 삶이란 이런 것이지"(Such is life as a sphereling)를 "속국 신세" 쪽으로 줄일지(제안, 선택 사항)
- 이전 게임 확인 남은 것: event 32513("GFM KO Test"), 뒤집힌 조건문 4줄(법·인력), 숌부르크 선 디시전, 원장 화면, 바이에른·실론·체로키 인디언령, 리플랸드스카야 현, 베르디안스크(지도)

## 바로 다음 할 일
- 툴팁 8줄 게임 확인 결과 대응(`:` 줄). 그다음 9단계 남은 것: 배포 허락(디시 글쓴이·유캎 한패 폰트·GFM 디스코드)·GitHub
- 추천 effort: **medium**

## 참고
- 폴더: 프로젝트 `~/projects/GFM-KOR`(`sources/` git 제외), GFM 원본 `~/projects/Greater-Flavor-Mod`, 게임 `/mnt/c/Program Files (x86)/Victotria II`(철자 그대로), 시험 모드 `mod/GFM_KO_TEST`(런처 "GFM KO Test", 예전 디시 빌드라 이름이 지금과 다름), 한글판 `mod/GFM_KOR`, 서브모드 사본 `mod/GFM_KOR Fantasy Formables`·`mod/GFM_KOR Fluff Decisions`, 배포용 얹는 모드 `mod/GFM_Korean`·`mod/GFM Korean Fantasy Formables`·`mod/GFM Korean Fluff Decisions`
- 게임 덮어쓰기: `build/`의 여섯 폴더(GFM_KOR·서브모드 사본 2·GFM_Korean·서브모드 얹는 모드 2)를 `rsync -a --delete --checksum <폴더>/ <게임 mod>/<폴더>/` + `.mod` 6개 복사, 확인은 `cmp` 또는 `diff -rq`(GFM_KOR 전체 약 3분). 글만 바꿨으면 `localisation/`만 rsync
- 검사 도구: 같은 틀 `python3 tools/same_frame.py [[<서브모드 폴더>/]events/<파일>.txt ...]`, 지명 `python3 tools/place_names.py [events|loc]`. 둘 다 결과는 사람이 읽고 판단
- 긴 일괄 작업은 `setsid nohup <스크립트> >> sources/<로그> 2>&1 < /dev/null &`로 세션과 떼어 돌림
- 로그 `/mnt/c/Users/jh511/Documents/Paradox Interactive/Victoria II/<GFM_KO_TEST|GFM_KOR>/logs/` (game.log는 CP949)
- 번역: `python3 tools/translate.py <CSV | [<서브모드 폴더>/]events/<파일>.txt> --model opus`, 2차 검토 `python3 tools/review.py <같은 꼴>` (갱신분만: `--tm <임시> --out <임시>`)
- 이름 판정: 지방 `tools/prov_names.py`, 나라·정당 `tools/country_names.py`, 스크립트 이름 바꾸기 `tools/script_names.py`(서브모드 포함). 모두 제안 파일 → 사용자 확인 → `--apply`
- 손으로 고친 줄은 status `검수`
- 용어집 다시 만들기: `glossary/vanilla.tsv` 지우고 `cd tools && python3 glossary.py` (손 검수 줄 미리 빼 두고 다시 적용)
- 게임 `mod/GFM`은 건드리지 않음. 게임 폴더에 쓰기 전 사용자 확인
