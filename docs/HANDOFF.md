# HANDOFF — GFM 한글화

마지막 갱신: 2026-12-20 (세션 27). 상태 요약 `docs/status.md`, 계획·결정 `docs/plan.md`, 5단계 설계 `docs/step5-design.md`, 6단계 설계 `docs/step6-design.md`. 세션 1~3 상세 기록은 커밋 `da6104a`, 세션 5는 `beb2804`, 세션 6은 `75ebd6f`, 세션 7은 `b3cfc5c`, 세션 8은 `4f50006`, 세션 9는 `8fa33ea`, 세션 10은 `29ec15a`, 세션 11은 `1edbcbb`, 세션 12는 `a98a472`, 세션 13은 `3ee00f6`, 세션 14는 `d15c2e3`, 세션 15는 `6241a92`, 세션 16은 `e7f2e77`, 세션 17은 `8b69a34`, 세션 18은 `6319cd4`, 세션 19는 `5d83000`, 세션 20은 `fcacf75`, 세션 21은 `b21de56`, 세션 22는 `fb51766`, 세션 23은 `df58228`, 세션 24는 `14c8494`, 세션 25는 `0535de1`, 세션 26은 `cf4ee03`의 이 파일.

## 작업 기준
- GFM 원본 작업 기준 커밋: **`fc9cd794`** (세션 27 fetch, 새 커밋 없음)
- "가져옴" 원문 해시 기준: `a18eb5f4` (2026-05-28)

## 하던 일 (세션 27: 8단계 갱신 흐름, 9단계 배포용 모드)
- 변경 목록 도구 `tools/changes.py [옛 GFM 커밋]` `391c9d4`: pull 뒤 translate.py로 돌릴 파일, script_names.py 필요 여부, 지울 저장소 줄(사라지거나 옮겨 간 키), 공백·문장부호만 바뀐 줄. 저장소는 안 건드림. 세션 14 갱신 재현으로 확인. 절차는 `docs/plan.md` "갱신 절차"
- 빠진 줄: `Independence.txt` 49510 선택지(세션 20에 재사용만 있어 저장 안 됨, 도구는 이미 고쳐져 있었음) → 채움
- 정리 `cf4ee03`: 1회용 도구 `import_dc.py`·`fix_adj.py`, `sources/font_test_backup_s17`(디시 압축과 같음)·빈 `script_names.tsv` 지움. 제안·로그 파일은 되살릴 수 없어 남김
- 게임 `mod/GFM`(원본 사본)을 `fc9cd794`로 덮어씀(사용자 허락, 백업 안 함, 24,114개 `cmp` 일치)
- **결정 25** `4951e21`: `build.py`가 배포용 얹는 모드 `build/GFM_Korean/`(런처 "GFM Korean", 원본과 다른 395개 파일, `dependencies = { "Greater Flavor Mod" }`)도 만듦. 원본 + GFM_Korean = GFM_KOR 확인. 서브모드 얹는 모드는 나중
- 게임 `mod/`에 GFM_Korean 새로 넣고 GFM_KOR 덮어씀(395·24,152개 `cmp` 일치). **게임 확인은 아직**

## 막힌 곳
- event 32513 툴팁 "시야젠"이 "젠??"으로 보임. 빌드 바이트는 정상, 이 툴팁 경로에서 0xBD가 빠지는 것으로 추정 — "GFM KO Test"로 원래 문제인지 확인 대기
- 배포용 `.mod`에 `user_dir`이 없어 세이브가 어느 폴더로 가는지 모름(게임 확인 때 봄)
- 이전부터: 지방 이벤트 콘솔 실행 시 `$PROVINCENAME$` 빈칸(정상), `event 566777744` 원본에서도 튕김

## 답 안 한 질문
- 없음. **게임 확인 부탁(세션 27)**: "Greater Flavor Mod" + "GFM Korean"만 켜고 메뉴 한글, `event 49510` 선택지 "절대 안 된다! 악명 1 증가", `event 44123` 베이커시티·포틀랜드, 저장한 세이브 위치
- 이전 게임 확인 남은 것: 뒤집힌 조건문 4줄(법·인력), 숌부르크 선 디시전, 원장 화면, 바이에른·실론·체로키 인디언령, 서브모드 디시전 창, 리플랸드스카야 현, 베르디안스크(지도)

## 바로 다음 할 일
- 사용자 게임 확인 결과 기록·대응(위). 문제없으면 9단계 남은 것: 서브모드 얹는 모드(불러오는 순서 시험부터) → 배포 허락·GitHub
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
