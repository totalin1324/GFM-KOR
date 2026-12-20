# HANDOFF — GFM 한글화

마지막 갱신: 2026-12-20 (세션 29). 상태 요약 `docs/status.md`, 계획·결정 `docs/plan.md`, 5단계 설계 `docs/step5-design.md`, 6단계 설계 `docs/step6-design.md`. 세션 1~3 상세 기록은 커밋 `da6104a`, 세션 5는 `beb2804`, 세션 6은 `75ebd6f`, 세션 7은 `b3cfc5c`, 세션 8은 `4f50006`, 세션 9는 `8fa33ea`, 세션 10은 `29ec15a`, 세션 11은 `1edbcbb`, 세션 12는 `a98a472`, 세션 13은 `3ee00f6`, 세션 14는 `d15c2e3`, 세션 15는 `6241a92`, 세션 16은 `e7f2e77`, 세션 17은 `8b69a34`, 세션 18은 `6319cd4`, 세션 19는 `5d83000`, 세션 20은 `fcacf75`, 세션 21은 `b21de56`, 세션 22는 `fb51766`, 세션 23은 `df58228`, 세션 24는 `14c8494`, 세션 25는 `0535de1`, 세션 26은 `cf4ee03`, 세션 27은 `826df75`, 세션 28은 `a214af2`의 이 파일.

## 작업 기준
- GFM 원본 작업 기준 커밋: **`856a1727`** (세션 31 pull: 이탈리아 디시전 조건만, 번역할 곳 0)
- "가져옴" 원문 해시 기준: `a18eb5f4` (2026-05-28)

## 하던 일 (세션 29: 게임 확인 정리, README, 허락 요청 초안)
- "필리핀 정복"은 Fantasy Formables 멕시코 디시전(노말엔 없음, 글만 본편 CSV)으로 문서 정정 `cf7ee6e`
- 툴팁 게임 확인: 필리핀 정복·아메리칸 프론티어 정상. `:` 겹침 원인 확인해 2줄 고침 `0ddd858` — `ALL_POPS_IN_THAT`는 엔진이 끝에 `:`를 붙임(줄바꿈 뺐더니 `::`) → 문구 끝 `:` 뺌 / `RANDOM_LIST_EFFECT` 디시 번역의 `.:` → `:`. 원인이 화면으로 확인돼 다시 보는 게임 확인은 생략. 게임 `mod/GFM_KOR`·`mod/GFM_Korean`에 번역 파일 2개씩 덮어씀(`cmp` 일치)
- 남은 게임 확인 정리: 이름·지명 표기류와 같은 방식이 이미 확인된 항목은 넘김(사용자). 원장(L 키)·신문은 쓰는 폰트가 모두 결정 19 연결이 든 디시 한글 폰트라 생략 → **꼭 해야 할 게임 확인 없음**
- README 작성(소개·필요한 것·설치·출처·저장소, "배포 파일 아직 없음·허락 확인 중") `84fcbbc`. GitHub 푸시(저장소 비공개 그대로)
- 허락 요청 초안 `docs/permission-drafts.md`: GFM 디스코드 짧은 질문(친구들과 하려고 만든 한글판을 GitHub에 공개해도 되나, 누구에게 묻나) + 파일 구성 답변, 디시 글쓴이·유캎 한패용. **결정 28**: 공식 GFM 서브모드로 넣어 달라고 하지 않음(사용자)

## 막힌 곳
- event 32513 툴팁 "시야젠"이 "젠??"으로 보임(빌드 바이트 정상, 게임 쪽 경로로 추정). 배포 안 막아 미룸
- 이전부터: 지방 이벤트 콘솔 실행 시 `$PROVINCENAME$` 빈칸(정상), `event 566777744` 원본에서도 튕김

## 답 안 한 질문
- 초안의 "디시전 파일 30개를 바꾼 이유(지방 이름 바꾸기 값)"를 보내기 전에 원본과 맞대 볼지
- README 출처에 디시 패치 글 번호·정확한 갤러리 이름을 넣을지
- 폰트를 실제로 누가 만들었는지(유캎 한패/디시 글쓴이) — 허락 받을 곳이 달라짐
- (선택) event 123615 선택지 "세력권 국가의 삶이란 이런 것이지"를 "속국 신세" 쪽으로 줄일지
- (제안) any_land_province "육지:"(영어 "Land:")를 "모든 육지 지방:"으로 풀지

## 바로 다음 할 일
- **비공식 패치 3.05(CreatineCore) + 한글 패치 같이 도는지 시험**(사용자 지정 첫 작업). 원본 서브모드 "GFM Unofficial Patch"(폴더 `GFM Patch v3.05`, "Greater Flavor Mod"에만 의존, 글은 `creatinecore.csv` 34줄, "GFM Korean"과 겹치는 파일 없음)
  1. 사용자: 비공식 패치(moddb·nexusmods)를 받아 `dinput8.dll`·`dgVoodoo.config`·`z_CreatineCore`를 게임 폴더(`v2game.exe` 있는 곳)에 넣음. 되돌리기는 셋을 지우면 됨. 넣은 파일을 먼저 읽어 봄(`z_CreatineCore`에 영어 글이 더 있는지)
  2. "Greater Flavor Mod" + "GFM Unofficial Patch" + "GFM Korean"으로 튕김·한글(메뉴·이벤트·툴팁)·패치 기능(생산 화면 "Show/hide colonies" 등) 확인. 걸리는 곳: 한글 DLL(`lua51.dll`)과 `dinput8.dll` 충돌, dgVoodoo가 글자 표시에 주는 영향
  3. 괜찮으면 34줄 번역 + 패치 서브모드용 얹는 모드 빌드(FF·Fluff와 같은 방식)
- 그다음: GFM 디스코드는 관리자가 GitHub 공개 허락 + gfm-setup-guide 링크 제안(세션 30). 디시 글쓴이·유캎 한패 허락(사용자, 초안 `docs/permission-drafts.md`) → 저장소 공개·배포 파일(GitHub Releases zip)·라이선스 → 관리자에게 링크
- 추천 effort: **medium** (게임 시험·DLL 충돌 원인 가리기)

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
