# HANDOFF — GFM 한글화

마지막 갱신: 2026-12-19 (세션 21). 상태 요약 `docs/status.md`, 계획·결정 `docs/plan.md`, 5단계 설계 `docs/step5-design.md`, 6단계 설계 `docs/step6-design.md`. 세션 1~3 상세 기록은 커밋 `da6104a`, 세션 5는 `beb2804`, 세션 6은 `75ebd6f`, 세션 7은 `b3cfc5c`, 세션 8은 `4f50006`, 세션 9는 `8fa33ea`, 세션 10은 `29ec15a`, 세션 11은 `1edbcbb`, 세션 12는 `a98a472`, 세션 13은 `3ee00f6`, 세션 14는 `d15c2e3`, 세션 15는 `6241a92`, 세션 16은 `e7f2e77`, 세션 17은 `8b69a34`, 세션 18은 `6319cd4`, 세션 19는 `5d83000`, 세션 20은 `fcacf75`의 이 파일.

## 작업 기준
- GFM 원본 작업 기준 커밋: **`881a6596`** (세션 21에 `d9f9968b`에서 pull)
- "가져옴" 원문 해시 기준: `a18eb5f4` (2026-05-28)

## 하던 일 (세션 21) — 커밋 `6e8f045`~`45165f5`
- **GFM `881a6596` pull**: 번역 영향은 `MAD_ADJ` 영어("Madagascarian"→"Malagasy")뿐. 한글 "마다가스카르령" 유지, 해시만 갱신. 나머지는 "GFM Patch v3.05" 파일
- **같은 틀 문장 통일**(`6e8f045`, 도구 `bd8de9c`): `tools/same_frame.py` — 영어에서 대문자 낱말·숫자를 가린 틀이 같은 줄을 묶고, 대표 한글과의 어절 차이가 영어 차이보다 큰 줄을 냄
  - 육로 끊김 두 틀(Sitka·Yakutat 등 199줄, 18·24가지 표현) → 사용자가 정한 표현으로 180줄
  - 작은 묶음 89줄은 많이 쓰인 쪽으로. 할양(양도 아님), 스페인(에스파냐 아님), The Porte→오스만 조정, Dahomey→다호메이
  - 남은 15줄은 영어가 다르거나 이름이 여러 어절이라 걸린 것(그대로)
- **지명을 지도 이름에 맞춤**(`379f299`, `45165f5`): `tools/place_names.py` — 문장 속 지방 영어 이름의 지도 한글이 번역에 없는 줄을 냄. 게임에서 이벤트 제목 "테셴"과 알림 "테신"이 함께 떠서 시작
  - 이벤트 170줄·디시전 65줄을 지도 이름으로(예: 테셴→테신, 포트라라미→포트래러미, 튀르케스탄→투르키스탄)
  - 지도 이름이 틀린 8곳은 지도를 고침: 에세키보·부셰르·봉핑·이냐밍가·싼먼·욀란드·베르베라·카프아이시앵(V2ME 이름 바꾸기 같은 이름도)
  - 같은 줄의 뚜렷한 오타도 고침(뒤르크멘인→투르크멘인, 크리스티니아나→크리스티아니아, 포토스→포토시)
- 게임 확인(사용자): 장밋빛 지도 "¤40000을" 정상, 테셴 틀 문장 정상
- 게임 `mod/GFM_KOR`에는 **`379f299`까지** 덮어씀(24,152개 `cmp` 일치). `45165f5`(디시전 65줄)는 아직 안 넣음

## 막힌 곳
- 디시에서 가져온 디시전 문장 중 번역이 문장을 줄여 지명을 아예 뺀 줄이 있음(예: 인도 철수 디시전에 델리·봄베이 목록 없음). 지명 검사에 계속 걸림. 손대지 않음
- 지명 검사는 이름이 같은 다른 곳을 못 가림(Natal: 지도는 브라질 나타우, 디시전은 남아프리카 나탈). 사람이 읽고 판단
- 이전부터: 번역할 글이 없는 이벤트 파일(72개)에서 `review.py`가 FileNotFoundError(무해), 대체 글자 게임 확인 남은 화면, 디시 줄 일부만 번역(`COLONIZE_LIFE_RATING`, `REMOVE_TECHNOLOGYVIEW_RESEARCH_TOOLTIP`), 로비 `?플레이어?`
- `event 566777744`는 원본 GFM에서도 콘솔로 부르면 튕김. 이름 확인에 쓰지 말 것

## 답 안 한 질문
- `45165f5` 빌드를 게임 "GFM_KOR"에 덮어쓸지
- 지도 이름이 의심스러운 6곳: Gold Coast 황금해안(문장 골드코스트) / Heligoland 헬리골란트(헬골란트) / Lake Michigan 미시건호(미시간호) / Huancayo 우안카요(우앙카요) / Sea of Japan 일본해(문장 동해) / San Antonio 산안토니오·샌앤토니오(문장 샌안토니오)
- 디시전 제목 "Treaty of Paris"가 "에스파냐령 식민지 요구"로 옮겨짐 — "파리 조약"으로 바꿀지
- 일반 문장 지명 약 600줄도 이어서 맞출지
- 이전부터: "1835년 부양가"(Bullanga, 검토는 "불랑가"), 디시 줄 "줄룰란드-나탈 이름 변경"(`EVTNAME6010`) 줄루랜드로 맞출지, 게임 확인 남은 것·손질 134줄 목록(사용자: 나중에), 바이에른·실론 / 체로키 "인디언령" / 숌부르크 선 / 원장 화면 / 바랴기야령 / "GFM Unofficial Patch" 7단계 포함 / 외교 버튼 이름 통일 / 검토 세션 분리·배포 방식·반자동 게임 확인

## 바로 다음 할 일
- **위 질문(덮어쓰기·지도 이름 6곳·파리 조약)에 답 받고 반영 → 일반 문장 지명 600줄**: `python3 tools/place_names.py loc` 결과 중 [디시전] 아닌 줄을 이름별로 읽고, 표기만 다른 줄을 지도 이름에 맞춤(세션 21 방식: 줄별 (옛, 새) 표 → 미리보기 → 전부 읽기 → 반영, status `검수`)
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
