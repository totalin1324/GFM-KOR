# HANDOFF — GFM 한글화

마지막 갱신: 2026-12-19 (세션 23). 상태 요약 `docs/status.md`, 계획·결정 `docs/plan.md`, 5단계 설계 `docs/step5-design.md`, 6단계 설계 `docs/step6-design.md`. 세션 1~3 상세 기록은 커밋 `da6104a`, 세션 5는 `beb2804`, 세션 6은 `75ebd6f`, 세션 7은 `b3cfc5c`, 세션 8은 `4f50006`, 세션 9는 `8fa33ea`, 세션 10은 `29ec15a`, 세션 11은 `1edbcbb`, 세션 12는 `a98a472`, 세션 13은 `3ee00f6`, 세션 14는 `d15c2e3`, 세션 15는 `6241a92`, 세션 16은 `e7f2e77`, 세션 17은 `8b69a34`, 세션 18은 `6319cd4`, 세션 19는 `5d83000`, 세션 20은 `fcacf75`, 세션 21은 `b21de56`, 세션 22는 `fb51766`의 이 파일.

## 작업 기준
- GFM 원본 작업 기준 커밋: **`881a6596`** (세션 23 시작 때 새 커밋 없음)
- "가져옴" 원문 해시 기준: `a18eb5f4` (2026-05-28)

## 하던 일 (세션 23) — 커밋 `3bc1eff`
- **변수 뒤 조사 659줄 고침**(세션 22 결정 방식). `$변수$` 바로 뒤에 조사가 괄호 없이 박힌 줄은 897줄
  - 게임에 나오는 줄만 대상: 이벤트·디시전 문장, 스크립트에 키 이름이 나오는 줄(전쟁 명분 등), 엔진 문구(text·newstext·newtext), 서브모드(Fantasy Formables·Fluff Decisions)에서 쓰는 줄 → 760곳
  - ① 이벤트 조건과 그 이벤트를 보내는 쪽 조건에서 나라·지방이 하나로 정해지고, 정부 형태별 이름까지 받침이 같으면 조사 고정(26곳. 예: 영국만 보내는 이벤트 `$FROMCOUNTRY$이`)
  - 나머지는 Opus 판정($4.2): ② "정부"·"지방"·"주"·"지역"·"년" 낱말 230곳 ③ 괄호 꼴 490곳
  - 760곳 전부 읽고 9곳 손 고침: 글자 겹침 "(이)여여" 등 6곳, `$FROMCOUNTRY_ADJ$ 정부가`→`$FROMCOUNTRY$ 정부가`, 군대 행동인데 "정부는"을 넣은 곳, "동맹국인 ~ 정부가"
  - 반영 줄 status `검수`. 바뀐 칸이 한글·상태뿐이고 파일별 줄 수가 같음을 확인. 빌드 통과
  - 일회용 도구·결과: `sources/josa/`(git 제외). `ctx.py` 사용처·값 후보 찾기, `josa.py` 제안(`proposal.tsv`)·`--apply`, `preview.txt` 바꾸기 전→후 전체
- 게임 `mod/GFM_KOR`에는 **아직 안 씀**(세션 22 빌드까지 들어 있음)

## 막힌 곳
- 보내는 쪽을 따라가는 자동 판별은 흔한 범위 바꾸기(나라 태그·FROM·지방 번호)만 앎. 실제로는 값이 하나인데 ②·③으로 간 곳이 있을 수 있음(틀린 조사는 아님)
- 저장소 TSV의 한글 칸은 csv 따옴표째 저장돼 있음(따옴표가 든 줄). 줄을 탭으로 나눈 값과 `read_tm` 값이 다름 → 첫 반영 시도가 멈춰서 되돌린 뒤 날 줄 단위로 다시 반영함
- 이전부터: 지명 검사에 계속 걸리는 496줄(오탐 등), 다른 이벤트 한글이 통째로 들어간 디시 줄 찾는 방법 미정, 지방 이벤트 콘솔 실행 시 `$PROVINCENAME$` 빈칸(정상), `review.py` FileNotFoundError(무해), `event 566777744` 원본에서도 튕김

## 답 안 한 질문
- 게임에서 안 쓰는 키(지워진 이벤트 글 등)의 변수 뒤 조사 258줄도 괄호 꼴로 바꿀지(지금은 그대로)
- 지도 이름 의심 6곳(보류): Gold Coast 황금해안(문장 골드코스트) / Heligoland 헬리골란트(헬골란트) / Lake Michigan 미시건호(미시간호) / Huancayo 우안카요(우앙카요) / Sea of Japan 일본해(문장 동해) / San Antonio 산안토니오·샌앤토니오(문장 샌안토니오)
- 지도와 다른 나라·주 이름 맞출지: 나라 에리반(예레반)·시아크(시악)·콜하푸르(콜라푸르)·나지란(나즈란)·상해(상하이), 주 아크리(아크레)
- 호주 Charleville 지도 "찰레빌" 표기
- 다른 이벤트 한글이 들어간 디시 줄을 따로 찾아볼지
- "GFM Unofficial Patch"를 7단계에 넣을지
- 이전부터: "1835년 부양가"(검토는 "불랑가"), `EVTNAME6010` "줄룰란드-나탈 이름 변경", 게임 확인 남은 것·손질 134줄(사용자: 나중에), 바이에른·실론 / 체로키 "인디언령" / 숌부르크 선 / 원장 화면 / 바랴기야령 / 외교 버튼 이름 통일 / 검토 세션 분리·배포 방식·반자동 게임 확인

## 바로 다음 할 일
- **게임 폴더에 세션 23 빌드 덮어쓰기(사용자 확인 후) → 게임 확인**: 조사 고친 줄. 예: event 6038 제목 "…이 항구 사용 제안을 수락했습니다"(영국), 외교 요청 "…이(가) 우리나라에게 동맹을 제안했다", 전쟁 명분 "… 주를 획득하라". 함께 event 36938 새 본문(세션 22)
  - 덮어쓰기: `rsync -a --delete --checksum build/GFM_KOR/` + `build/GFM_KOR.mod` 복사, 확인은 `cmp`
- 그다음: **7단계** 서브모드 Fantasy Formables·Fluff Decisions 사본 빌드(`docs/plan.md` 7번: `.mod`의 `dependencies`를 `"GFM_KOR"`로, `path`를 사본 경로로 → 서브모드가 한글 GFM에 붙는지 게임 확인)
- 추천 effort: **medium**

## 참고
- 폴더: 프로젝트 `~/projects/GFM-KOR`(`sources/` git 제외), GFM 원본 `~/projects/Greater-Flavor-Mod`, 게임 `/mnt/c/Program Files (x86)/Victotria II`(철자 그대로), 시험 모드 `mod/GFM_KO_TEST`(런처 "GFM KO Test", 예전 디시 빌드라 이름이 지금과 다름), 한글판 `mod/GFM_KOR`
- 검사 도구: 같은 틀 `python3 tools/same_frame.py [events/<파일>.txt ...]`, 지명 `python3 tools/place_names.py [events|loc]`. 둘 다 결과는 사람이 읽고 판단
- 긴 일괄 작업은 `setsid nohup <스크립트> >> sources/<로그> 2>&1 < /dev/null &`로 세션과 떼어 돌림
- 로그 `/mnt/c/Users/jh511/Documents/Paradox Interactive/Victoria II/<GFM_KO_TEST|GFM_KOR>/logs/` (game.log는 CP949)
- 번역: `python3 tools/translate.py <CSV | events/<파일>.txt> --model opus`, 2차 검토 `python3 tools/review.py <CSV | events/<파일>.txt>` (갱신분만: `--tm <임시> --out <임시>`)
- 이름 판정: 지방 `tools/prov_names.py`, 나라·정당 `tools/country_names.py`, 스크립트 이름 바꾸기 `tools/script_names.py`. 모두 제안 파일 → 사용자 확인 → `--apply`
- 손으로 고친 줄은 status `검수`
- 용어집 다시 만들기: `glossary/vanilla.tsv` 지우고 `cd tools && python3 glossary.py` (손 검수 줄 미리 빼 두고 다시 적용)
- 게임 `mod/GFM`은 건드리지 않음. 게임 폴더에 쓰기 전 사용자 확인
