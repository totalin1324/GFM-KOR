# HANDOFF — GFM 한글화

마지막 갱신: 2026-12-20 (세션 24). 상태 요약 `docs/status.md`, 계획·결정 `docs/plan.md`, 5단계 설계 `docs/step5-design.md`, 6단계 설계 `docs/step6-design.md`. 세션 1~3 상세 기록은 커밋 `da6104a`, 세션 5는 `beb2804`, 세션 6은 `75ebd6f`, 세션 7은 `b3cfc5c`, 세션 8은 `4f50006`, 세션 9는 `8fa33ea`, 세션 10은 `29ec15a`, 세션 11은 `1edbcbb`, 세션 12는 `a98a472`, 세션 13은 `3ee00f6`, 세션 14는 `d15c2e3`, 세션 15는 `6241a92`, 세션 16은 `e7f2e77`, 세션 17은 `8b69a34`, 세션 18은 `6319cd4`, 세션 19는 `5d83000`, 세션 20은 `fcacf75`, 세션 21은 `b21de56`, 세션 22는 `fb51766`, 세션 23은 `df58228`의 이 파일.

## 작업 기준
- GFM 원본 작업 기준 커밋: **`881a6596`** (세션 24 시작 때 새 커밋 없음)
- "가져옴" 원문 해시 기준: `a18eb5f4` (2026-05-28)

## 하던 일 (세션 24)
- 세션 23 빌드 게임에 덮어씀. 안 쓰는 줄 변수 뒤 조사 괄호 꼴 219줄(`$ORDER$이탈리아`처럼 낱말 첫 글자인 6줄 제외) — 커밋 `dfba06f`
- 지명·나라 이름 119줄(사용자 결정) — `dfba06f`
  - 황금 해안(골드코스트 문장도, 받침 조사 고침)·헬골란트·미시간(호)·우앙카요·샌안토니오(텍사스만)·예레반·시악·콜라푸르·나즈란·상하이
  - 브라질 Acre는 아크리(지도 아크레도 고침, 나라 ACR·ACE와 문장 약 40줄). 쿠르드 Akre·이스라엘 Acre·스페인어 보카데아크레·산안토니오 데 베하르는 그대로
  - 동해/일본해 구분: 지도는 그대로(East Sea 동해, Sea of Japan 일본해), 문장 속 Sea of Japan 9줄 동해→일본해. 찰레빌 유지
- **디시 가져옴 줄 오류 찾기·다시 옮기기** — 커밋 `79f9460`·`e300972`
  - 이름 키 뺀 42,088줄을 Sonnet으로 "한글이 이 영어의 번역인가" 검사($25.55) → 857줄: 다른 글 425(한 칸씩 밀림, GFM이 영어를 바꿔 옛 번역이 남음 — 예: 수에즈→"파나마 운하 장악", 장군 특성 +3→"+2 공격", 아프리카 식민지 편성 디시전 70줄이 같은 일반 문구), 자작 해설 78, 문장 통째 빠짐·추가 354
  - 엔진 메시지 조각 28줄·뒤집힌 조건문 4줄 빼고 825줄을 다시 옮겨지게 표시(해시 `redo`) → `translate.py --model opus`($5.53). 다른 줄은 함께 안 바뀜 확인
  - 2차 검토(새 줄만, $1.67) 8줄 + 짧은 줄 전부·같은 영어 맞대기로 17줄 손질: 용어집 오역 Upper House 여당→상원, Insurance Companies 투자 은행→보험 회사, Local Consciousness 국지적 투쟁성→지역 정치의식 / 증기 프리깃→증기 호위함 / 프로빈스→지방 / 북경→베이징 등. 지도 보로네츠→보로네시(용어집도)
  - 게임 확인 정상: event 372401 카빌리 봉기, event 952504 아체, 장군 특성 "공격 +5"와 능력치 일치, 지도 보로네시, 툴팁 "지역 정치의식"
  - 도구·결과 `sources/dcmix/`(git 제외): `check.py` 모델 검사(`model.json`, `flagged.tsv`), `mark.py` 재번역 표시, `redo.sh`, `review_new.py`, `fix_after.py` 손질, `new_view.txt` 새 줄 전체
- 게임 `mod/GFM_KOR`에 최신 빌드 덮어씀(24,152개 `cmp` 일치)

## 막힌 곳
- 새로 옮긴 긴 줄 약 550줄은 한 줄씩 다 읽지 않음(2차 검토·같은 영어 맞대기만)
- `translate.py` 결과에 진짜 줄바꿈이 든 줄이 1개 나옴(`EVTDESC16070`) → 손으로 `\n`으로 고침. 도구는 그대로
- 이전부터: 지명 검사에 계속 걸리는 줄(오탐 등), 지방 이벤트 콘솔 실행 시 `$PROVINCENAME$` 빈칸(정상), `review.py` FileNotFoundError(무해), `event 566777744` 원본에서도 튕김

## 답 안 한 질문
- "GFM Unofficial Patch"를 7단계에 넣을지(무엇인지 설명함. 제안: 그 패치를 안 쓰면 뺌)
- 뒤집힌 조건문 4줄(인력이 많습니다/적습니다, 법이 ~입니다/아닙니다)은 게임에서 실제 조건과 맞는지 본 뒤 결정
- 이전부터: "1835년 부양가"(검토는 "불랑가"), `EVTNAME6010` "줄룰란드-나탈 이름 변경", 게임 확인 남은 것·손질 134줄(사용자: 나중에), 바이에른·실론 / 체로키 "인디언령" / 숌부르크 선 / 원장 화면 / 바랴기야령 / 외교 버튼 이름 통일 / 검토 세션 분리·배포 방식·반자동 게임 확인

## 바로 다음 할 일
- **7단계** 서브모드 Fantasy Formables·Fluff Decisions 사본 빌드(`docs/plan.md` 7번: `.mod`의 `dependencies`를 `"GFM_KOR"`로, `path`를 사본 경로로 → 서브모드가 한글 GFM에 붙는지 게임 확인). 서브모드 번역 줄(세션 23 `SUBMOD` 키)도 빌드에 들어가는지 확인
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
