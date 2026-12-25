# HANDOFF — GFM 한글화

마지막 갱신: 2026-12-25 (세션 33). 상태 요약 `docs/status.md`, 계획·결정 `docs/plan.md`, 5단계 설계 `docs/step5-design.md`, 6단계 설계 `docs/step6-design.md`. 세션 1~3 상세 기록은 커밋 `da6104a`, 세션 5는 `beb2804`, 세션 6은 `75ebd6f`, 세션 7은 `b3cfc5c`, 세션 8은 `4f50006`, 세션 9는 `8fa33ea`, 세션 10은 `29ec15a`, 세션 11은 `1edbcbb`, 세션 12는 `a98a472`, 세션 13은 `3ee00f6`, 세션 14는 `d15c2e3`, 세션 15는 `6241a92`, 세션 16은 `e7f2e77`, 세션 17은 `8b69a34`, 세션 18은 `6319cd4`, 세션 19는 `5d83000`, 세션 20은 `fcacf75`, 세션 21은 `b21de56`, 세션 22는 `fb51766`, 세션 23은 `df58228`, 세션 24는 `14c8494`, 세션 25는 `0535de1`, 세션 26은 `cf4ee03`, 세션 27은 `826df75`, 세션 28은 `a214af2`, 세션 31은 `ccde134`, 세션 32는 `82a908d`의 이 파일. 세션 31 이전 번호는 기록을 다시 쓰기 전 것이라 지금 저장소와 다름(옛→새 대응 `sources/commit-map.tsv`, 백업 `sources/backup-before-rewrite.bundle`).

## 작업 기준
- GFM 원본 작업 기준 커밋: **`856a1727`** (세션 31 pull: 이탈리아 디시전 조건만, 번역할 곳 0)
- "가져옴" 원문 해시 기준: `a18eb5f4` (2026-05-28)

## 하던 일 (세션 33: 원칙 문서·검사 스킬·깨진 글) — 커밋만 함, 푸시 안 함
- `docs/원칙.md`(목표, 건드리지 않을 것, 완료 기준)와 `/verify` 스킬, 새 검사 `tools/check_tm.py`: `c8b1e63`
- 게임에서 깨지는 글 27줄(변수 기호 `$`, 한자, 폰트에 없는 한글, 조약 이름 등): `92e382a`
- 글자 사이 `?`·깨진 기호 검사와 증명 예시: `4bd4bb8`
- 기술 향상 알림 5줄과 오역 4줄: `6f65f39`. Red Guard를 "적위대"로 통일: `82dfb6e`. "고칠 것" 기록: `6c4d113`
- `/verify`: 빌드 통과, 번역할 곳·지울 줄 0, 글 실패 56줄(아래 "고칠 것" 1번, 전부터 있던 것), 의심 6줄은 읽고 문제없음, 증명 14가지 모두 잡음
- agy 검토 받음(바뀐 번역 33줄은 원문 대조까지): 번역 문제 없음, 검사 도구 지적 3건은 재현해 보고 "고칠 것" 4~6번에. 첫 시도는 agy 안에서 셸 명령이 거부돼 실패 → 전역 `wrap-up` 스킬을 자료 파일만 읽히는 방식으로 바꿈
- **아직 반영 안 된 곳:** 저장소 `build/`, 게임 폴더, 릴리스 zip(`v2026.12.20`)은 예전 글(세션 31 뒤 "모든 육지 지방", 세션 32·33 수정분). 게임 화면도 안 봄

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
4. `tools/check_tm.py` 깨진 글자 검사: 원문에 `(Why?)` 같은 외국어 물음이 있으면 원문 쪽만 세어, 한글의 깨진 글자 하나를 놓침(지금 놓친 줄은 0). 양쪽을 같은 기준으로 세고 prove 예시 추가
5. `tools/check_tm.py` `$` 짝 검사: `$`가 짝수 개로 깨지면(예: `FROMCOUNTRY$과 $COUNTRY`) 전체 줄 검사가 놓침(지금 놓친 줄은 0). 변수를 뺀 뒤 `$`가 남는지로 바꾸고 prove 예시 추가
6. `tools/check_tm.py`와 `/verify` 설명에는 용어도 본다고 적혀 있으나 용어집을 넘기지 않아 실제로는 안 봄. 용어집을 넘기거나 설명에서 "용어"를 빼기

## 막힌 곳
- event 32513 툴팁 "시야젠"이 "젠??"으로 보임(빌드 바이트 정상, 게임 쪽 경로로 추정). 배포 안 막아 미룸
- 이전부터: 지방 이벤트 콘솔 실행 시 `$PROVINCENAME$` 빈칸(정상), `event 566777744` 원본에서도 튕김

## 답 안 한 질문
- 로컬 커밋을 GitHub에 푸시할까요?

## 바로 다음 할 일
- **"고칠 것" 1번 (a)**: `?`가 감싼 32줄을 지운 결과를 표로 보여주고 확인받기 — 추천 effort: **low**
- 그다음 2027-01-05 전후 원본 갱신(`docs/plan.md` 갱신 절차 1~9번). 2026-12-25 fetch 기준 `856a1727` 뒤 26커밋(`6db4fad2`) 대기, pull 안 함
- 릴리스 전 게임 확인은 필수. 이때 기술 향상 알림에 효과 내용이 나오는지도 보기(`TECH_REPEAT` 배치를 바꿈)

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
