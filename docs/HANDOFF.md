# HANDOFF — GFM 한글화

마지막 갱신: 2026-12-20 (세션 25). 상태 요약 `docs/status.md`, 계획·결정 `docs/plan.md`, 5단계 설계 `docs/step5-design.md`, 6단계 설계 `docs/step6-design.md`. 세션 1~3 상세 기록은 커밋 `da6104a`, 세션 5는 `beb2804`, 세션 6은 `75ebd6f`, 세션 7은 `b3cfc5c`, 세션 8은 `4f50006`, 세션 9는 `8fa33ea`, 세션 10은 `29ec15a`, 세션 11은 `1edbcbb`, 세션 12는 `a98a472`, 세션 13은 `3ee00f6`, 세션 14는 `d15c2e3`, 세션 15는 `6241a92`, 세션 16은 `e7f2e77`, 세션 17은 `8b69a34`, 세션 18은 `6319cd4`, 세션 19는 `5d83000`, 세션 20은 `fcacf75`, 세션 21은 `b21de56`, 세션 22는 `fb51766`, 세션 23은 `df58228`, 세션 24는 `14c8494`의 이 파일.

## 작업 기준
- GFM 원본 작업 기준 커밋: **`fc9cd794`** (세션 25에 pull. 바뀐 것은 `GFM Patch v3.05/patch.ini` 한 줄 `LOAD_DLL_FROM_MOD_FOLDER=1`, 번역 영향 없음)
- "가져옴" 원문 해시 기준: `a18eb5f4` (2026-05-28)

## 하던 일 (세션 25)
- 세션 24 커밋 52개 GitHub push
- **7단계 서브모드 사본 끝** — 커밋 `160eb41`
  - 서브모드가 키로 부르는 글 335개는 이미 한글. 스크립트에 영어로 박힌 이벤트 문장 299줄(FF 246·FD 53) Opus 번역($0.45, 재사용 54), 지방·주 이름 98곳(`script_names.py`, 지도 이름 24 + Opus 음역 74 $0.46, Arkham 아컴은 사용자)
  - Sonnet 2차 검토($0.18) 6줄 + 299줄 전체 읽기 → 12줄 손질 `검수`(중핵→코어, 주류 문화→수용 문화, 섬유 호황→양모 붐, 남부 원뿔 지대→남미 남부, 애틀란타→애틀랜타, 마르치키타→마르치키타호)
  - 저장소 `tm/submods/<서브모드 폴더>/events·decisions/`. 도구(`translate`·`review`·`same_frame`·`place_names`·`script_names`)가 `"GFM Fantasy Formables/events/NAF_e.txt"` 꼴 입력을 받음. 서브모드 목록은 `tools/loc.py` `SUBMODS`
  - `build.py`: 사본 `GFM_KOR Fantasy Formables`·`GFM_KOR Fluff Decisions`(name `GFM_KOR … Submod`, dependencies `"GFM_KOR"`), 문장 CSV는 서브모드 자기 `localisation/gfmkor_ff|fd_script.csv`(키 `KOFF_`/`KOFD_`, 본편 `KOE_`와 안 겹침). 리팩터 뒤 GFM_KOR 결과가 이전과 24,152개 `cmp` 일치
  - `translate.py`: 재사용만 있는 파일은 저장이 안 되던 것 고침
- 게임 확인 정상: event 123650 "백색 함대의 방문", 44132229 "크리올호 사건", 4207053 "미국인들의 수락"(서브모드가 본편 파일을 덮는 이벤트)
- 스크린샷에서 찾아 고침: 뉴아프리카→신아프리카(나라 이름, 서브모드 7 + 본편 3줄) `dd59374`, `ANY_ALL` 하나/모두→아무 지방(사용자) `2e6b855`
- 게임 `mod/`에 GFM_KOR·사본 2개 덮어씀(24,152·70·58개 `cmp` 일치). docs `ac0d392`
- 지도 로스엔젤레스→로스앤젤레스, 애틀란타→애틀랜타(따르던 줄·용어집 7줄, 사용자) `c641e1f` → 게임 `mod/` 세 폴더 덮어씀(`cmp` 일치)
- 도구·결과 `sources/step7/`(git 제외): `names.tsv` 이름 제안, `translate.sh`·`review.sh`, `review/` 검토 결과, `view.py`·`view.txt` 전체 보기, `fix_after.py` 손질 기록(이미 반영돼 다시 돌리면 멈춤)

## 막힌 곳
- 없음. 서브모드 디시전 창과 지방 이름을 바꾸는 디시전(비잔티움 부활 등)은 조건 맞추기가 어려워 게임에서 아직 안 봄
- 이전부터: 지명 검사에 계속 걸리는 줄(오탐 등), 지방 이벤트 콘솔 실행 시 `$PROVINCENAME$` 빈칸(정상), `review.py` FileNotFoundError(무해), `event 566777744` 원본에서도 튕김

## 답 안 한 질문
- 뒤집힌 조건문 4줄(인력이 많습니다/적습니다, 법이 ~입니다/아닙니다) — 게임에서 실제 조건과 맞는지 본 뒤 결정
- 이전부터: "1835년 부양가"(검토는 "불랑가"), `EVTNAME6010` "줄룰란드-나탈 이름 변경", 게임 확인 남은 것·손질 134줄(사용자: 나중에), 바이에른·실론 / 체로키 "인디언령" / 숌부르크 선 / 원장 화면 / 바랴기야령 / 외교 버튼 이름 통일 / 검토 세션 분리·배포 방식·반자동 게임 확인

## 바로 다음 할 일
- (나중 할 일) GFM Unofficial Patch: 사용자가 마음에 들어 함. 1차 범위 뒤에 비공식 패치를 깔고 한패와 같이 도는지 시험 → 34줄 번역·사본 빌드(status "다음 할 일"에 순서)
- **8단계** 갱신 흐름 정리(`docs/plan.md` 8번: `git pull` → 변경 목록 → 번역 → 빌드). 세션 14에 본편만 한 번 시험함 → 서브모드(`tm/submods/`)까지 포함해 한 번에 도는 절차·도구로 정리. 먼저 게임에서 "아무 지방"·신아프리카 툴팁 확인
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
