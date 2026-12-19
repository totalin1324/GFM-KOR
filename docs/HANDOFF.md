# HANDOFF — GFM 한글화

마지막 갱신: 2026-12-19 (세션 22). 상태 요약 `docs/status.md`, 계획·결정 `docs/plan.md`, 5단계 설계 `docs/step5-design.md`, 6단계 설계 `docs/step6-design.md`. 세션 1~3 상세 기록은 커밋 `da6104a`, 세션 5는 `beb2804`, 세션 6은 `75ebd6f`, 세션 7은 `b3cfc5c`, 세션 8은 `4f50006`, 세션 9는 `8fa33ea`, 세션 10은 `29ec15a`, 세션 11은 `1edbcbb`, 세션 12는 `a98a472`, 세션 13은 `3ee00f6`, 세션 14는 `d15c2e3`, 세션 15는 `6241a92`, 세션 16은 `e7f2e77`, 세션 17은 `8b69a34`, 세션 18은 `6319cd4`, 세션 19는 `5d83000`, 세션 20은 `fcacf75`, 세션 21은 `b21de56`의 이 파일.

## 작업 기준
- GFM 원본 작업 기준 커밋: **`881a6596`** (세션 21에 `d9f9968b`에서 pull)
- "가져옴" 원문 해시 기준: `a18eb5f4` (2026-05-28)

## 하던 일 (세션 22) — 커밋 `b85bada`·`a5ba093`·`3f9e405`
- GFM 원본 새 커밋 없음(`881a6596` 그대로)
- **일반 문장 지명 218줄**(`b85bada`): `place_names.py loc` 결과 중 디시전 아닌 594줄(보류 6곳 제외)을 전부 읽고, 표기만 다른 줄을 지도 이름에 맞춤(티플리스→트빌리시, 에리반→예레반, 레발→탈린 등). "?리"로 깨지던 2줄 → 기우므리. 같은 커밋에 디시전 제목 "파리 조약"
  - 손대지 않은 줄: 인명(David·Castro), 가문(Bourbon), 배(노르만톤호), 다른 곳(남아프리카 나탈, 캘리포니아 산타바버라), 번역에서 지명 빠진 줄, 나라·정부·주 이름(예전 판정)
  - 방법: 줄별 (파일, 키, 옛, 새) 표 → 미리보기 → 전부 읽기 → 반영(status `검수`). 받침 바뀐 조사 3줄은 미리보기에서 잡음
- **오역 고침 14줄**(`a5ba093`): 독일 수도 선택 이벤트 33042(설명·선택지가 영어와 어긋남), 시악 조약 이벤트 952508~952510(골드코스트 등 다른 이벤트 한글), 튜토리얼 tut_1a_35·37(브뤼셀→브뤼헤, 영어 꼬리, "일시중지 해제")
- **지도 이름 10곳 표준 표기로**(`3f9e405`): 에든버러·사우샘프턴·과들루프·클리블랜드·이리·이리호·몬트세랫·지바·벨렝·샤를빌. 따르던 줄(V2ME 이름 바꾸기 8곳, 클리블랜드 중재 이벤트 7줄 등)·용어집 9줄도. 과달루페-이달고 조약은 멕시코라 그대로
- 게임 `mod/GFM_KOR`에 `3f9e405` 빌드까지 덮어씀(24,152개 `cmp` 일치)
- **이벤트 창 제목 위치**: 한글 제목 폰트가 칸 맨 위에서 시작해 위로 붙어 보여 `build.py`에서 창 4종 제목을 15 내림. 게임에 창 파일 4개 덮어씀(`cmp` 일치), event 33042에서 정상 확인. 게임 확인(사용자): 33042 설명·선택지, 지도 에든버러·과들루프 정상

## 막힌 곳
- 지명 검사에 계속 걸리는 줄 496개(디시전 96 포함)는 대부분 오탐·번역에서 지명 빠짐·나라/주 이름. 다시 돌려도 같은 줄이 나옴
- 디시 "가져옴" 줄 중 다른 이벤트 한글이 통째로 들어간 줄이 더 있을 수 있음(세션 22에 시악 조약·독일 수도 선택에서 발견). 찾을 방법 미정(영어·한글 길이 비율이나 지명 불일치로 후보를 뽑는 정도)
- 이전부터: 번역할 글이 없는 이벤트 파일(72개)에서 `review.py` FileNotFoundError(무해), 대체 글자 게임 확인 남은 화면, 디시 줄 일부만 번역(`COLONIZE_LIFE_RATING`, `REMOVE_TECHNOLOGYVIEW_RESEARCH_TOOLTIP`), 로비 `?플레이어?`
- `event 566777744`는 원본 GFM에서도 콘솔로 부르면 튕김. 이름 확인에 쓰지 말 것

## 답 안 한 질문
- 지도 이름 의심 6곳(보류 중): Gold Coast 황금해안(문장 골드코스트) / Heligoland 헬리골란트(헬골란트) / Lake Michigan 미시건호(미시간호) / Huancayo 우안카요(우앙카요) / Sea of Japan 일본해(문장 동해) / San Antonio 산안토니오·샌앤토니오(문장 샌안토니오)
- 지도와 다른 나라·주 이름을 맞출지: 나라 에리반(지도 예레반)·시아크(시악)·콜하푸르(콜라푸르)·나지란(나즈란)·상해(상하이), 주 아크리(지도 아크레)
- 호주 Charleville 지도 "찰레빌" 표기
- 다른 이벤트 한글이 들어간 디시 줄을 따로 찾아볼지
- 이전부터: "1835년 부양가"(Bullanga, 검토는 "불랑가"), 디시 줄 "줄룰란드-나탈 이름 변경"(`EVTNAME6010`), 게임 확인 남은 것·손질 134줄 목록(사용자: 나중에), 바이에른·실론 / 체로키 "인디언령" / 숌부르크 선 / 원장 화면 / 바랴기야령 / "GFM Unofficial Patch" 7단계 포함 / 외교 버튼 이름 통일 / 검토 세션 분리·배포 방식·반자동 게임 확인

## 바로 다음 할 일
- **게임 확인(세션 22 빌드, "GFM_KOR")**: 지도 클리블랜드, 기우므리 방문 이벤트, 지방 이벤트 제목이 날짜와 안 겹치는지. 그다음 7단계(서브모드 Fantasy Formables·Fluff Decisions 사본 빌드, `docs/plan.md` 7번) 시작 — "GFM Unofficial Patch" 포함 여부 답 먼저
- 추천 effort: **high**

## 참고
- 폴더: 프로젝트 `~/projects/GFM-KOR`(`sources/` git 제외), GFM 원본 `~/projects/Greater-Flavor-Mod`, 게임 `/mnt/c/Program Files (x86)/Victotria II`(철자 그대로), 시험 모드 `mod/GFM_KO_TEST`(런처 "GFM KO Test", 예전 디시 빌드라 이름이 지금과 다름), 한글판 `mod/GFM_KOR`(빌드 후 `rsync -a --delete --checksum build/GFM_KOR/`로 덮어씀 + `build/GFM_KOR.mod` 복사, 확인은 `cmp`)
- 검사 도구: 같은 틀 `python3 tools/same_frame.py [events/<파일>.txt ...]`(전체 몇 초), 지명 `python3 tools/place_names.py [events|loc]`(전체 약 25초). 둘 다 결과는 사람이 읽고 판단
- 긴 일괄 작업은 `setsid nohup <스크립트> >> sources/<로그> 2>&1 < /dev/null &`로 세션과 떼어 돌림
- 로그 `/mnt/c/Users/jh511/Documents/Paradox Interactive/Victoria II/<GFM_KO_TEST|GFM_KOR>/logs/` (game.log는 CP949)
- 번역: `python3 tools/translate.py <CSV | events/<파일>.txt> --model opus`(끊겨도 다시 돌리면 이어감), 2차 검토 `python3 tools/review.py <CSV | events/<파일>.txt>` (갱신분만: `--tm <임시> --out <임시>`)
- 이름 판정: 지방 `tools/prov_names.py`(`--states` 주, `--all` 지방 전체 오류 검사), 나라·정당 `tools/country_names.py`, 스크립트 이름 바꾸기 `tools/script_names.py`. 모두 제안 파일 → 사용자 확인 → `--apply`
- 손으로 고친 줄은 status `검수`
- 용어집 다시 만들기: `glossary/vanilla.tsv` 지우고 `cd tools && python3 glossary.py` (손 검수 줄 미리 빼 두고 다시 적용)
- 게임 `mod/GFM`은 건드리지 않음. 게임 폴더에 쓰기 전 사용자 확인
