# HANDOFF — GFM 한글화

마지막 갱신: 2026-12-20 (세션 28). 상태 요약 `docs/status.md`, 계획·결정 `docs/plan.md`, 5단계 설계 `docs/step5-design.md`, 6단계 설계 `docs/step6-design.md`. 세션 1~3 상세 기록은 커밋 `da6104a`, 세션 5는 `beb2804`, 세션 6은 `75ebd6f`, 세션 7은 `b3cfc5c`, 세션 8은 `4f50006`, 세션 9는 `8fa33ea`, 세션 10은 `29ec15a`, 세션 11은 `1edbcbb`, 세션 12는 `a98a472`, 세션 13은 `3ee00f6`, 세션 14는 `d15c2e3`, 세션 15는 `6241a92`, 세션 16은 `e7f2e77`, 세션 17은 `8b69a34`, 세션 18은 `6319cd4`, 세션 19는 `5d83000`, 세션 20은 `fcacf75`, 세션 21은 `b21de56`, 세션 22는 `fb51766`, 세션 23은 `df58228`, 세션 24는 `14c8494`, 세션 25는 `0535de1`, 세션 26은 `cf4ee03`, 세션 27은 `826df75`의 이 파일.

## 작업 기준
- GFM 원본 작업 기준 커밋: **`20497340`** (세션 28 pull, 옛 기준 `fc9cd794`)
- "가져옴" 원문 해시 기준: `a18eb5f4` (2026-05-28)

## 하던 일 (세션 28: 배포용 모드 게임 확인, 첫 실제 갱신)
- "Greater Flavor Mod" + "GFM Korean" 게임 확인: 메뉴 한글, `event 49510` 선택지, `event 44123` 지명(지도·툴팁) 정상. 세이브는 원본과 같은 `Victoria II/GFM/save games`(의존 모드가 원본 `user_dir`을 따름). **결정 26**: 이대로 둠(`user_dir` 안 넣음)
- 게임에서 찾아 고친 것: ① 이벤트 설명이 `~`에서 끊김(44123 "약 300"에서 끝) → 저장소 `~` 80줄 전부 `-`, `build.py`가 한글에 `~` 있으면 멈춤 ② "인구가 100.0%% 바뀝니다" — `$PERC$`에 엔진이 %를 붙임, % 중복 4줄 ③ "생활등급: 증가 15합니다" 어순 3줄 ④ 저장 창 문구가 두 줄로 넘쳐 입력칸과 겹침 → "저장할 파일 이름:" ⑤ 44123 제목 "화물 기차"→"포장마차 행렬". 고친 줄은 `검수`
- GFM `20497340` pull → 갱신 절차(`docs/plan.md`)를 처음 실제로 돌림: `PagaesLoc.csv` 새 2줄(시베리아 디시전) Opus 번역, Sonnet 검토 의심 0, 지울 줄 0, 빌드 "변경됨 0줄"
- 게임 `mod/` 네 폴더 덮어씀(GFM_KOR 24,153·서브모드 70·58·GFM_Korean 395개 `cmp` 일치)
- 서브모드 얹는 모드 불러오는 순서 시험 성공(FF 이벤트 4207053 "완벽하다."): 원본·원본 서브모드·GFM Korean 셋에 의존하면 셋 모두를 이김. **결정 27** `build.py`가 "GFM Korean Fantasy Formables Submod"(20개)·"GFM Korean Fluff Decisions Submod"(15개)도 만듦, 원본 서브모드 + 얹는 모드 = 한글 사본(70·58개 일치). 게임 `mod/`에 넣음(`diff` 일치)

## 막힌 곳
- event 32513 툴팁 "시야젠"이 "젠??"으로 보임. 빌드 바이트는 정상, 이 툴팁 경로에서 0xBD가 빠지는 것으로 추정 — "GFM KO Test"로 원래 문제인지 확인 대기
- 이전부터: 지방 이벤트 콘솔 실행 시 `$PROVINCENAME$` 빈칸(정상), `event 566777744` 원본에서도 튕김

## 답 안 한 질문
- 없음. **게임 확인 부탁(세션 28 빌드)**: 세션 28 빌드 확인 끝(44123 설명·제목·툴팁 %·생활등급 어순, 저장 창 "저장할 파일 이름:")
- **게임의 원본 서브모드 사본**(`mod/GFM Fantasy Formables`·`mod/GFM Fluff Decisions`)이 옛 버전(FF 9·Fluff 1개 다름, FF `SLU_e.txt` 없음). 한글 서브모드 얹는 모드 확인 전에 최신 원본으로 덮어쓸지
- 게임 확인(결정 27): 이벤트 6개(FF 4207086·4413218·123615, Fluff 123651·123572·601) 한글 확인됨. 남은 것: 서브모드 디시전 창(미국 "백색 함대" 등)
- 이전 게임 확인 남은 것: event 32513("GFM KO Test"), 뒤집힌 조건문 4줄(법·인력), 숌부르크 선 디시전, 원장 화면, 바이에른·실론·체로키 인디언령, 서브모드 디시전 창, 리플랸드스카야 현, 베르디안스크(지도)

## 바로 다음 할 일
- 게임 확인 결과 기록·대응. 9단계 남은 것: 배포 허락·GitHub
- 추천 effort: **medium**

## 참고
- 폴더: 프로젝트 `~/projects/GFM-KOR`(`sources/` git 제외), GFM 원본 `~/projects/Greater-Flavor-Mod`, 게임 `/mnt/c/Program Files (x86)/Victotria II`(철자 그대로), 시험 모드 `mod/GFM_KO_TEST`(런처 "GFM KO Test", 예전 디시 빌드라 이름이 지금과 다름), 한글판 `mod/GFM_KOR`, 서브모드 사본 `mod/GFM_KOR Fantasy Formables`·`mod/GFM_KOR Fluff Decisions`
- 게임 덮어쓰기: `build/`의 네 폴더(GFM_KOR·서브모드 사본 2·GFM_Korean)를 `rsync -a --delete --checksum <폴더>/ <게임 mod>/<폴더>/` + `.mod` 4개 복사, 확인은 `cmp`(GFM_KOR 전체 약 3분)
- 검사 도구: 같은 틀 `python3 tools/same_frame.py [[<서브모드 폴더>/]events/<파일>.txt ...]`, 지명 `python3 tools/place_names.py [events|loc]`. 둘 다 결과는 사람이 읽고 판단
- 긴 일괄 작업은 `setsid nohup <스크립트> >> sources/<로그> 2>&1 < /dev/null &`로 세션과 떼어 돌림
- 로그 `/mnt/c/Users/jh511/Documents/Paradox Interactive/Victoria II/<GFM_KO_TEST|GFM_KOR>/logs/` (game.log는 CP949)
- 번역: `python3 tools/translate.py <CSV | [<서브모드 폴더>/]events/<파일>.txt> --model opus`, 2차 검토 `python3 tools/review.py <같은 꼴>` (갱신분만: `--tm <임시> --out <임시>`)
- 이름 판정: 지방 `tools/prov_names.py`, 나라·정당 `tools/country_names.py`, 스크립트 이름 바꾸기 `tools/script_names.py`(서브모드 포함). 모두 제안 파일 → 사용자 확인 → `--apply`
- 손으로 고친 줄은 status `검수`
- 용어집 다시 만들기: `glossary/vanilla.tsv` 지우고 `cd tools && python3 glossary.py` (손 검수 줄 미리 빼 두고 다시 적용)
- 게임 `mod/GFM`은 건드리지 않음. 게임 폴더에 쓰기 전 사용자 확인
