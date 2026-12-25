# HANDOFF — GFM 한글화

마지막 갱신: 2026-12-24 (세션 32). 상태 요약 `docs/status.md`, 계획·결정 `docs/plan.md`, 5단계 설계 `docs/step5-design.md`, 6단계 설계 `docs/step6-design.md`. 세션 1~3 상세 기록은 커밋 `da6104a`, 세션 5는 `beb2804`, 세션 6은 `75ebd6f`, 세션 7은 `b3cfc5c`, 세션 8은 `4f50006`, 세션 9는 `8fa33ea`, 세션 10은 `29ec15a`, 세션 11은 `1edbcbb`, 세션 12는 `a98a472`, 세션 13은 `3ee00f6`, 세션 14는 `d15c2e3`, 세션 15는 `6241a92`, 세션 16은 `e7f2e77`, 세션 17은 `8b69a34`, 세션 18은 `6319cd4`, 세션 19는 `5d83000`, 세션 20은 `fcacf75`, 세션 21은 `b21de56`, 세션 22는 `fb51766`, 세션 23은 `df58228`, 세션 24는 `14c8494`, 세션 25는 `0535de1`, 세션 26은 `cf4ee03`, 세션 27은 `826df75`, 세션 28은 `a214af2`, 세션 31은 `ccde134`의 이 파일. 세션 31 이전 번호는 기록을 다시 쓰기 전 것이라 지금 저장소와 다름(옛→새 대응 `sources/commit-map.tsv`, 백업 `sources/backup-before-rewrite.bundle`).

## 작업 기준
- GFM 원본 작업 기준 커밋: **`856a1727`** (세션 31 pull: 이탈리아 디시전 조건만, 번역할 곳 0)
- "가져옴" 원문 해시 기준: `a18eb5f4` (2026-05-28)

## 하던 일 (세션 32: 글 오류 정리) — 모두 푸시함
- 미뤄 둔 글 오류 4줄(하노버 튜토리얼 오역, 생활 등급·연구 툴팁, 사각지주 설명): `79377db`
- 한글 줄에 영어 원문이 붙거나 섞인 디시 줄 72개. 대부분 영어만 지웠고, 영어로 남은 부분은 번역, 뜻이 틀린 곳은 고침. 모두 `검수`: `0ae88a1`
- 워싱턴 천도 디시전 제목 "워싱턴 D." → "워싱턴으로 천도": `ccde134`
- 확인은 임시 폴더 시험 빌드까지(깨진 글자 0, 변경됨 0줄). 게임 화면은 안 봄
- **아직 반영 안 된 곳:** 저장소 `build/`, 게임 폴더, 릴리스 zip(`v2026.12.20`)은 예전 글. 세션 31 뒤에 고친 "모든 육지 지방"과 함께 다음 갱신 때 반영

## 고칠 것
`tools/check_tm.py`를 돌리면 아래 1번의 56줄이 "깨진 글자"로 나온다. 모두 고치기 전에 표로 보여주고 사용자 확인을 받는다.

1. 깨진 글자 56줄
   - (a) 양쪽을 `?`가 감싼 32줄(모두 `text`, 예: `?$ACTOR$?의`): 양쪽 `?`를 지우는 규칙으로 한 번에. 진짜 물음표인 줄은 빼고, 적용 전에 전부 보여주기
     - `DIPLOMACY_FILTER_NEIGHBOURS_TOOLTIP` `DIPLOMACY_FILTER_ENEMIES_TOOLTIP` `DIPLOMACY_FILTER_ALLIES_TOOLTIP` `PRODUCTION_TOGGLE_FILTER_TOOLTIP` `BECOME`
     - `ALLIANCE_WE_ACCEPT_3` `ALLIANCE_WE_DECLINE_4` `ALLIANCE_OTHER_ACCEPT_3` `ALLIANCE_OTHER_ACCEPT_4` `CANCELALLIANCE_THEY_ACCEPT_3` `CANCELALLIANCE_OTHER_ACCEPT_3` `REMOVE_CALLALLY_WE_ACCEPT_4` `REMOVE_CALLALLY_OTHER_ACCEPT_3` `CALLALLY_OTHER_DECLINE_3`
     - `ASKMILITARYACCESS_OTHER_ACCEPT_4` `ASKMILITARYACCESS_OTHER_ACCEPT_6` `ASKMILITARYACCESS_WE_DECLINE_4` `ASKMILITARYACCESS_WE_DECLINE_6` `ASKMILITARYACCESS_OTHER_DECLINE_4` `CANCELASKMILITARYACCESS_OTHER_ACCEPT_4` `GIVEMILITARYACCESS_OTHER_ACCEPT_4` `GIVEMILITARYACCESS_OTHER_DECLINE_4`
     - `REMOVEFROMSPHERE_WE_ACCEPT_LOG` `REMOVEFROMSPHERE_THEY_ACCEPT_4` `DISCREDIT_THEY_ACCEPT_2` `INCREASEOPINION_THEY_ACCEPT_2` `DECREASEOPINION_THEY_ACCEPT_6` `DECREASEOPINION_WE_ACCEPT_6` `EXPELADVISORS_WE_ACCEPT_3` `WARSUBSIDIES_THEY_ACCEPT_5` `WARSUBSIDIES_WE_ACCEPT_5` `CANCEL_WARSUBSIDIES_OTHER_ACCEPT_4`
   - (b) 글자가 사라진 14줄(예: `스??힐리`): 원문을 보고 표로
     - `LFD` `SWA` `treaty_of_kutahya_title` `EVTNAME31281` `EVTNAME31285` `choshu_five_desc` `EVTDESC187922` `EVTDESC700001` `EVTDESC1905301_NEWS_LONG` `EVTDESC31308` `some_fake_ANY_57` `REMOVE_EVTOPTB14010` `REMOVE_EVTDESC17070` `REMOVE_GUNBOAT_WE_ACCEPT_LOG`
   - (c) 외국어 악센트가 깨진 10줄(예: `G?n?ral`): 게임 폰트가 악센트 글자를 표시하는지 먼저 확인하고, 안 되면 한글 표기로. 참고: `docs/plan.md` 결정 7에 한패 DLL 아래서 악센트 글자가 사라진다는 2026-12-03 게임 확인이 있고, 빌드가 악센트를 ASCII로 바꾼다
     - `brz_cabinda` `EVTNEWS23222_short` `EVTDESC203701` `goldendesc` `EVTDESC131512` `EVTDESC120013` `EVTDESC900022` `EVTDESC900023` `EVTDESC743342` `war_minister_boulanger_desc`
2. `AGRESSION_WAR_NAME_COMMUNISM`의 변수 오타 `$SECON_COUNTRY$` → `$SECOND_COUNTRY$`. 원본 어디에도 없는 변수 이름을 잡는 검사를 `tools/check_tm.py`에, 예시를 `.claude/skills/verify/prove.py`에 추가
3. `TECH_ONCE_1`~`TECH_ONCE_3` 수정표: `$EFFECT$`가 빠지고 `$TYPE$`가 `_3`에 있음(같은 꼴이던 `TECH_REPEAT`는 원문 변수에 맞춰 고침)

## 막힌 곳
- event 32513 툴팁 "시야젠"이 "젠??"으로 보임(빌드 바이트 정상, 게임 쪽 경로로 추정). 배포 안 막아 미룸
- 이전부터: 지방 이벤트 콘솔 실행 시 `$PROVINCENAME$` 빈칸(정상), `event 566777744` 원본에서도 튕김

## 답 안 한 질문
- 없음

## 바로 다음 할 일
- **2027-01-05 전후 원본 갱신**(`docs/plan.md` 갱신 절차 1~9번, 게임 폴더 복사와 새 릴리스까지) — 추천 effort: **low**
- 2026-12-24 fetch 기준 `856a1727` 뒤 17커밋(`78108d99`) 대기, 아직 pull 안 함. 보어 전쟁·중동·러시아·오스만 이벤트가 많이 바뀜
- 그 전에 할 일이 필요하면 `docs/status.md` 미룸 항목

## 참고
- 비공식 패치(3.05)는 깔 때 게임 폴더·`mod/GFM`·`mod/GFM_KOR`·`mod/GFM_KO_TEST`의 `interface/temp_frontend.gui`를 자기 판으로 바꾸고(원래 파일 `.v2dll.bak`), 켠 모드 폴더에 `interface/password.gui`·빈 `save games`를 만듦. 게임 사본과 원본을 맞댈 때 이 차이는 패치 탓
- 경제 모드는 별도 저장소 `~/projects/GFM-Economic`(같은 GFM 원본 사본을 씀)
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
