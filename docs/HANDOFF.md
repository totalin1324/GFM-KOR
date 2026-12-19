# HANDOFF — GFM 한글화

마지막 갱신: 2026-12-20 (세션 26). 상태 요약 `docs/status.md`, 계획·결정 `docs/plan.md`, 5단계 설계 `docs/step5-design.md`, 6단계 설계 `docs/step6-design.md`. 세션 1~3 상세 기록은 커밋 `da6104a`, 세션 5는 `beb2804`, 세션 6은 `75ebd6f`, 세션 7은 `b3cfc5c`, 세션 8은 `4f50006`, 세션 9는 `8fa33ea`, 세션 10은 `29ec15a`, 세션 11은 `1edbcbb`, 세션 12는 `a98a472`, 세션 13은 `3ee00f6`, 세션 14는 `d15c2e3`, 세션 15는 `6241a92`, 세션 16은 `e7f2e77`, 세션 17은 `8b69a34`, 세션 18은 `6319cd4`, 세션 19는 `5d83000`, 세션 20은 `fcacf75`, 세션 21은 `b21de56`, 세션 22는 `fb51766`, 세션 23은 `df58228`, 세션 24는 `14c8494`, 세션 25는 `0535de1`의 이 파일.

## 작업 기준
- GFM 원본 작업 기준 커밋: **`fc9cd794`** (세션 26 fetch, 새 커밋 없음)
- "가져옴" 원문 해시 기준: `a18eb5f4` (2026-05-28)

## 하던 일 (세션 26: 미뤄 둔 것 정리)
- 외교 용어 `15ffa91`: Opinion→**발언력**(31곳이 Influence와 같은 "영향력"이었음), Increase/Decrease Opinion→발언력 증가/감소(창 제목·버튼 같게), War Subsidies→**전시 보조금**. 문장 51줄을 "어느 나라에서 누구의 발언력"이 맞게 다시 씀 + 용어집 3줄. 오역 3개(받는 나라 "우리나라에", 수입 색 §R→§G, 보조금 중단 뜻). 줄루랜드-나탈. 그대로 둠: 부양가(스페인어 ll→ㅇ), 바랴기야령
- `c87e66c`: **캅카스** 통일 121줄(코카서스·카프카스 → 캅카스, 지도 북캅카스·블라디캅카스 포함). 지방(지도) 이름 7곳을 같은 영어의 주 이름에 맞춤(디마슈크·알카히라·무라쿠시·하리코프·류블린·빌나·수발키) + 영어에 지도 이름이 그대로 든 문장 8줄. 디시 오타(에이커·상아 해안·에스파냐와의·터키 등), 1898 파리 조약 "악명 5 획득" 넣음, 깨진 변수 `$COUNTR$$` 4줄
- 배포 방식: 포르투갈어판(`Gabriel-Ovidor/GFM---PT-BR`, 번역 CSV만 GFM 의존 모드로 배포) 참고 → **얹는 방식 게임 시험 성공** `45d7ba6`(의존 모드의 같은 이름 이벤트·CSV·폰트가 원본을 이김, 시험 폴더 삭제) → **결정 22~24** `e541dc2`: 배포는 얹는 방식(바뀐 파일만, 지금 394개) / 검토 세션 분리 안 함 / 반자동 게임 확인 안 함
- 게임 확인(사용자): 발언력 버튼·디마슈크·알카히라·하리코프·아무 지방·신아프리카·예카테리노다르 등 정상 `c38bfd4`. 리플랸디야현 띄어쓰기
- 러시아 현 이름은 러시아식 `28238cf`: 리플랸드스카야 현·쿠를랸드스카야 현·에스틀랸드스카야 현·리톱스카야 현(7줄, 사용자). Kray·Oblast·Emirat(부하라 토후국 등)과 갈린 지명 59묶음은 그대로 `c9eb7a4`
- 빌드 → 게임 `mod/` 세 폴더 덮어씀(24,152·70·58개 `cmp` 일치)
- 고친 목록·도구 `sources/session26/`(git 제외): `apply.py`(키→새 한글, `검수`), `replace.py`(저장소 전체 바꾸기, 로그 `replace_log.tsv`), `key_replace.py`(키 지정 바꾸기)

## 막힌 곳
- event 32513 툴팁 "캅카스 부왕령이(가) 시야젠에 코어를 얻습니다"가 "젠??"으로 보임. 빌드 바이트는 정상, 이 툴팁 경로에서 0xBD가 빠지는 것으로 추정(같은 툴팁의 블라디캅카스는 정상). 우리 쪽에서 못 고침 — "GFM KO Test"로 원래 문제인지 확인 대기
- 게임 `mod/GFM`(원본 사본)이 작업 기준보다 옛 버전(129개 다름, 24개 없음) — 얹는 방식 전체 시험은 이 사본 갱신 뒤
- 이전부터: 지방 이벤트 콘솔 실행 시 `$PROVINCENAME$` 빈칸(정상), `review.py` FileNotFoundError(무해), `event 566777744` 원본에서도 튕김

## 답 안 한 질문
- 없음. 게임 확인 남은 것: 뒤집힌 조건문 4줄(법·인력), 숌부르크 선 디시전, 원장 화면, 바이에른·실론·체로키 인디언령, 서브모드 디시전 창, 리플랸드스카야 현, 베르디안스크(지도)
- (나중 할 일) GFM Unofficial Patch, 용어집 충돌 176줄 등은 status "다음 할 일"

## 바로 다음 할 일
- **8단계** 갱신 흐름 정리(`docs/plan.md` 8번: `git pull` → 변경 목록 → 번역 → 빌드). 세션 14에 본편만 한 번 시험함 → 서브모드(`tm/submods/`)까지 한 번에 도는 절차·도구로. 9단계 얹는 방식 출력(원본과 다른 파일만)과 이어지니 변경 목록 단계에서 같이 고려
- 추천 effort: **medium**

## 참고
- 폴더: 프로젝트 `~/projects/GFM-KOR`(`sources/` git 제외), GFM 원본 `~/projects/Greater-Flavor-Mod`, 게임 `/mnt/c/Program Files (x86)/Victotria II`(철자 그대로), 시험 모드 `mod/GFM_KO_TEST`(런처 "GFM KO Test", 예전 디시 빌드라 이름이 지금과 다름), 한글판 `mod/GFM_KOR`, 서브모드 사본 `mod/GFM_KOR Fantasy Formables`·`mod/GFM_KOR Fluff Decisions`
- 게임 덮어쓰기: `build/`의 세 폴더를 `rsync -a --delete --checksum <폴더>/ <게임 mod>/<폴더>/` + `.mod` 3개 복사, 확인은 `cmp`(GFM_KOR 전체 약 3분)
- 검사 도구: 같은 틀 `python3 tools/same_frame.py [[<서브모드 폴더>/]events/<파일>.txt ...]`, 지명 `python3 tools/place_names.py [events|loc]`. 둘 다 결과는 사람이 읽고 판단
- 긴 일괄 작업은 `setsid nohup <스크립트> >> sources/<로그> 2>&1 < /dev/null &`로 세션과 떼어 돌림
- 로그 `/mnt/c/Users/jh511/Documents/Paradox Interactive/Victoria II/<GFM_KO_TEST|GFM_KOR>/logs/` (game.log는 CP949)
- 번역: `python3 tools/translate.py <CSV | [<서브모드 폴더>/]events/<파일>.txt> --model opus`, 2차 검토 `python3 tools/review.py <같은 꼴>` (갱신분만: `--tm <임시> --out <임시>`)
- 이름 판정: 지방 `tools/prov_names.py`, 나라·정당 `tools/country_names.py`, 스크립트 이름 바꾸기 `tools/script_names.py`(서브모드 포함). 모두 제안 파일 → 사용자 확인 → `--apply`
- 손으로 고친 줄은 status `검수`
- 용어집 다시 만들기: `glossary/vanilla.tsv` 지우고 `cd tools && python3 glossary.py` (손 검수 줄 미리 빼 두고 다시 적용)
- 게임 `mod/GFM`은 건드리지 않음. 게임 폴더에 쓰기 전 사용자 확인
