# HANDOFF — GFM 한글화

마지막 갱신: 2026-12-20 (세션 31). 상태 요약 `docs/status.md`, 계획·결정 `docs/plan.md`, 5단계 설계 `docs/step5-design.md`, 6단계 설계 `docs/step6-design.md`. 세션 1~3 상세 기록은 커밋 `da6104a`, 세션 5는 `beb2804`, 세션 6은 `75ebd6f`, 세션 7은 `b3cfc5c`, 세션 8은 `4f50006`, 세션 9는 `8fa33ea`, 세션 10은 `29ec15a`, 세션 11은 `1edbcbb`, 세션 12는 `a98a472`, 세션 13은 `3ee00f6`, 세션 14는 `d15c2e3`, 세션 15는 `6241a92`, 세션 16은 `e7f2e77`, 세션 17은 `8b69a34`, 세션 18은 `6319cd4`, 세션 19는 `5d83000`, 세션 20은 `fcacf75`, 세션 21은 `b21de56`, 세션 22는 `fb51766`, 세션 23은 `df58228`, 세션 24는 `14c8494`, 세션 25는 `0535de1`, 세션 26은 `cf4ee03`, 세션 27은 `826df75`, 세션 28은 `a214af2`의 이 파일.

## 작업 기준
- GFM 원본 작업 기준 커밋: **`856a1727`** (세션 31 pull: 이탈리아 디시전 조건만, 번역할 곳 0)
- "가져옴" 원문 해시 기준: `a18eb5f4` (2026-05-28)

## 하던 일 (세션 31: 비공식 패치 한글판, 첫 배포)
- 비공식 패치 3.05 게임 시험: "Greater Flavor Mod" + "GFM Unofficial Patch" + "GFM Korean" 전부 정상(사용자). 패치 글 `creatinecore.csv` 34줄 번역·검수(첫 줄 `PRODUCTION_HIDE_COLONIAL_STATES`는 게임이 무시하는 첫 줄이라 제외), `loc.SUBMODS`에 `UP`으로 넣고 서브모드 글 파일 번역·검토·빌드·`changes.py` 지원. 얹는 모드 런처 "GFM Korean Unofficial Patch", 사본 "GFM_KOR Unofficial Patch". Esc 메뉴 "게임 재시작"으로 얹는 모드가 이김 확인
- 패치가 깔 때 게임 폴더·`mod/GFM`·`mod/GFM_KOR`·`mod/GFM_KO_TEST`의 `interface/temp_frontend.gui`를 자기 판으로 바꿈(원래 파일 `.v2dll.bak`). 게임 사본과 원본 맞댈 때 이 파일은 패치 탓. 켠 모드 폴더에 `interface/password.gui`·빈 `save games`도 만듦. 지도 종속국 색은 패치 `ENABLE_VASSAL_COLORS`(원본 서브모드 `patch.ini` 85%)
- GFM `856a1727` pull(이탈리아 디시전 조건만, 번역할 곳 0) → 빌드
- 도구 코드만 MIT(`LICENSE`), README 면책 문구. README 기준 원본에 커밋 날짜
- 첫 배포(GFM 디스코드 관리자에게 링크 보냄): GitHub 릴리스 "GFM 한글판 2026-12-20 (GFM 856a1727)"(태그 `v2026.12.20`, zip 4개). 배포 절차는 `docs/plan.md` 갱신 절차 9번(사용자: 갱신마다 날짜 갱신)
- 공개 전 커밋 기록 다시 씀: 작성자 주소를 GitHub 가림 주소로, 옛 기록에서 초안 문서 하나 뺌 → **문서에 적힌 세션 31 이전 커밋 번호는 지금 저장소와 다름**(옛→새 대응 `sources/commit-map.tsv`, 다시 쓰기 전 백업 `sources/backup-before-rewrite.bundle`). GitHub가 옛 커밋을 번호로 계속 보여 줘서 저장소를 지우고 같은 이름으로 다시 만든 뒤 공개(릴리스 다시 올림, 옛 번호 404 확인)

## 막힌 곳
- event 32513 툴팁 "시야젠"이 "젠??"으로 보임(빌드 바이트 정상, 게임 쪽 경로로 추정). 배포 안 막아 미룸
- 이전부터: 지방 이벤트 콘솔 실행 시 `$PROVINCENAME$` 빈칸(정상), `event 566777744` 원본에서도 튕김

## 답 안 한 질문
- README 출처에 디시 패치 글 번호·정확한 갤러리 이름을 넣을지
- (선택) event 123615 선택지 "세력권 국가의 삶이란 이런 것이지"를 "속국 신세" 쪽으로 줄일지
- (제안) any_land_province "육지:"(영어 "Land:")를 "모든 육지 지방:"으로 풀지

## 바로 다음 할 일
- 원본 갱신 따라가기(`docs/plan.md` 갱신 절차, **2주에 한 번**·2026-12-22 사용자). 2026-12-22 fetch 기준 `856a1727` 뒤 15커밋(`350d97f1`) 대기, 아직 pull 안 함
- `docs/status.md` 미룸 항목
- 경제 모드는 별도 저장소 `~/projects/GFM-Economic`(같은 GFM 원본 사본을 씀)
- 추천 effort: **low**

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
