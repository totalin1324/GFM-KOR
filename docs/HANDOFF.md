# HANDOFF — GFM 한글화

마지막 갱신: 2026-12-02 (세션 2)

구현 계획: `docs/plan.md` (결정 1~5 확정). 프로젝트 폴더 `~/projects/GFM-KO`, GFM 원본 `~/projects/Greater-Flavor-Mod`. 세션은 `~/projects/GFM-KO`에서 시작할 것.

## 확정된 목표 (사용자 승인)
- **목표:** Victoria 2 GFM을 화면 전체가 한글인 상태로 플레이
- **사용자:** 본인 + 다른 한국어 플레이어 (배포 예정)
- **분담:** 한글 출력(폰트·exe)과 바닐라 텍스트 → 기존 커뮤니티 한글 패치 / GFM이 추가·변경한 텍스트 → 이 프로젝트
- **번역 방식:** 디시 20166 번역을 초기값(상태 "가져옴")으로 → 빠진 줄은 `claude -p`로 번역 → 용어집(사용자 검수) 기준으로 다듬기 (2026-12-02 변경, 원래는 용어집 → 검수 → 일괄 번역)
- **1차 범위:** GFM 본편, Fantasy Formables, Fluff Decisions
- **범위:** 폰트를 새로 만들거나 exe를 고치지 않는다. 이미 있는 한글 폰트를 모드 안에 복사하고 연결만 바꾸는 것은 범위 안 (2026-12-02 확정)
- **범위 밖:** 바닐라 번역, 나머지 서브모드 9개
- **완료 기준:** 한글 패치 + GFM + 한글 서브모드를 켰을 때 GFM 이벤트·디시전·고유명사가 깨지지 않고 한글로 나온다. GFM 새 버전에서 바뀐/새 줄만 재번역해 갱신 가능
- **제약:** 번역은 원본과 분리 관리 (업데이트 추적)

## 한 것
### 세션 1
- git 연결: 원본 `Historical-Expansion-Mod/Greater-Flavor-Mod` master 추적, 최신 커밋(`3f706937`)만 shallow fetch. `core.autocrlf false`. 업데이트는 `git pull` (2026-12-02 새 clone도 같은 커밋 — GitHub pushed_at 12-01은 다른 브랜치로 추정)
- 원본 저장소 라이선스 미표기. 러시아어 번역판 존재 (Strategium.ru)

### 세션 2 (2026-12-02)
- 지난 세션 wrapup 누락 → 대화 기록에서 이 문서 복구
- GFM 디스코드: 개발진(`GFM` 태그)이 번역에 우호적. 포르투갈어판(Gans)에 "공식 번들은 불가, 그 언어 개발자가 품질 인정하면 `#gfm-setup-guide`에 비공식 승인 번역으로 게시, GitHub에 올려라". AI 번역 + 플레이하며 검수 방식에 반대 없음
- Gans 도구 `Gabriel-Ovidor/GFM---PT-BR` (MIT) 분석: DeepSeek 자동화, 변수 보호, 원문 해시 캐시. CSV만 번역, cp1252
- 한국어 기존 자료 확보. 원본 보관: `~/projects/GFM-KO/sources/` (git 제외. `dc20166_GFM_KO_original_engine.zip`, `dc20163_GFM_KO_project_alice.zip`은 PNG 위장 zip이라 그대로 압축 해제 가능, 유캎 한패 7z). HPM 합본은 mediafire 링크만:
  - 디시 20163 (앨리스용, UTF-8, CSV 97%) — 프로젝트 앨리스에서 GFM이 잘 안 돈다는 글(20177, 20178) 있음
  - 디시 20166 (원본 엔진용, CP949, 폰트+core.gfx/gui+CSV 95%) — 출발점 후보
  - HPM 0.4.6.3 한글 합본 (mediafire), 유캎 바닐라 한패 `Victoria 2 HOD KOR 141211.7z`
- 게임 설치 확인: `C:\Program Files (x86)\Victotria II`. 한패 DLL 이미 설치됨(해시 일치). 사용자가 예전에 한패를 설치해 둔 게임 폴더를 그대로 보관해 온 것. `mod/GFM`은 git 저장소와 별개 사본(2026-10-02)
- Claude Max 요금제로는 API 키 호출 불가 → 자동 번역은 `claude -p`로 Max 한도 사용 가능 (요금제 세부 미확인)
- `docs/plan.md` 작성 + 외부 검토 2회 반영 → 결정 1~5 확정
- 프로젝트를 OneDrive 밖으로 이전: `~/projects/GFM-KO` (git init, main, 미커밋) + GFM 원본 새로 clone `~/projects/Greater-Flavor-Mod` (같은 커밋 `3f706937`). OneDrive의 옛 저장소·`ko_sources/`·docs는 지우지 않고 남겨 둠 (사용자가 정리)

## 사용자 답변 대기
- 배포 방식: 패처(GFM 파일 비배포) vs 완성본 — 디스코드 반응상 완성본도 가능해 보이나 미확정. 허락은 배포 직전에 구하기로 함

### 세션 3 (2026-12-02) — 0단계 조립
- 게임 폴더에는 한패 DLL만 있고 바닐라 한글 CSV·`_kor` 폰트는 없음 (바닐라 `localisation`은 영어). → 시험에서 바닐라 텍스트는 영어로 나오는 게 정상
- 디시 20166 `core.gfx`는 최신 GFM과 폰트 외 부분도 다름(스프라이트 프레임 수, `.tga`/`.dds` 경로 등) → 통째로 쓰지 않고 **최신 GFM `core.gfx`에 폰트 매핑만 이름 기준으로 적용**(38개 변경). `core.gui`는 최신과 동일
- 디시 20166은 두 방식을 섞어 씀: `_kor` 이름으로 바꾸기 + `mapfont_56`·`vic_22_bl`은 같은 이름의 한글 폰트로 덮어쓰기. `garamond_*`(Main_14 등, ToolTip은 바뀜)는 그대로 남김 → 그 자리에서 한글이 보이는지가 확인할 점
- 조립: 게임 `mod/GFM_KO_TEST` + `GFM_KO_TEST.mod` (name "GFM KO Test", user_dir 분리). 최신 GFM 사본 + 디시 폰트 전부 + 디시 CSV 110개 덮어쓰기(GFM 109개 전부 + 디시에만 있는 `00000culture submod.csv`) + 이벤트 `54543342`(1830_GFM_MOR.txt)의 title/desc/첫 선택지를 CP949 한글로
- 조립 스크립트: 세션 scratchpad의 `overlay.py` (임시, 2단계에서 정식 빌드로 대체)

- **시험 1 결과: 튕김.** `setup.log`가 `1830_GFM_MON.txt` 다음(= 한글을 넣은 `1830_GFM_MOR.txt`)에서 끊김. 폰트·CSV·gfx 로딩은 통과. 한글 바이트는 모두 0xB0~0xC8 + 상위 trail(ASCII 섞임 없음) → **이벤트 스크립트에 CP949 한글 직접 넣기는 불가**로 판단
- 시험 2 준비: 이벤트 파일 원본 복구 후 title/desc/첫 선택지를 ASCII 키(`GFMKO_TEST_54543342_T/D/A`)로 바꾸고, 한글은 `localisation/zz_gfmko_test.csv`(CP949)에 넣음. 통과하면 6단계는 "스크립트 문장 → 새 키 + CSV" 방식으로 바꿈 (제안, 미확정)

- **시험 2 결과 (스크린샷):** 키 방식 통과 — 설명·첫 선택지 한글 정상, 날짜("13 1월, 1830")도 한글. 단 제목은 키 이름이 그대로 나옴 → CSV **첫 줄은 무시됨**(머리줄 취급). 빌드 시 CSV 첫 줄에 `Key;English;...` 머리줄 필수
- 시험 3 준비: `zz_gfmko_test.csv`에 머리줄 추가. 제목 폰트(vic_title → old_english_kor)에서 한글 표시 확인 필요

- **시험 3 결과:** 머리줄 추가 후 이벤트 제목 한글 정상(`old_english_kor`) → CSV 첫 줄 무시 확정. 툴팁(`Arial12_kor`) 한글 정상
- **로딩 화면 문구 깨짐:** "기록 파일 불러오는 중..."(`LOADING_HISTORY`)이 "扁废 利伱 吝..."로 나옴 = CP949 바이트를 GBK로 해석해 시스템 글꼴로 그린 것. Windows ACP는 949라 시스템 로캘 문제 아님. 로딩 문구 폰트는 gui/gfx에 없음(exe 내부) → 범위 밖(exe 수정 안 함). **사용자 결정: 로딩 문구는 영어로 둠** → 키 20개 명시 목록(`ADAPTING_HISTORY CREATE_WAVES CREATING_BORDERS CREATING_CHKSUM CREATING_PROVINCE CREATING_RIVERS CREATING_TEXTS CREATING_THE_WORLD EXECUTING_HISTORY INIT_MAP_LOGIC LOADING_DATABASES LOADING_DATABASES2 LOADING_GUI_DEF LOADING_HISTORY LOADING_MAP_SPRITES LOADING_SOUNDS LOAD_EVENTS LOAD_FLAGS LOAD_GFX MAP_PROPERLY_INIT`, `text.csv`·`darkness.csv`)를 시험 모드에 영어로 적용. 문구 매칭 방식은 오탐(텍사스 이벤트 등)이 나서 폐기

- **시험 4 결과 (스크린샷):** 디시전 탭(결정 목록·설명), 외교 화면(강대국 일람·국가 목록·버튼·관계 표) 한글 모두 정상, 빈칸/□ 없음 → garamond 계열이 남은 자리도 문제 없음
- **폰트 연결 방식 결정(0단계 결론):** 최신 GFM `core.gfx`에 디시 20166 폰트 매핑을 이름 기준으로 적용 + 디시 폰트 파일 전부 `gfx/fonts/`에 복사 (= 시험 모드 방식). 3단계에서 자동화
- **6단계 방식(시험으로 확인):** 스크립트 문장은 CP949 한글 직접 삽입 불가(튕김) → 빌드 때 ASCII 새 키로 바꾸고 한글은 CSV에
- 발견: `CLN`(GFM 내부 정리용 더미 국가)이 국가 목록에 "CLN"으로 표시. 최신 GFM은 이름을 공백(" ")으로 두는데 디시는 "CLN"으로 채움 → 1단계 가져오기 때 GFM 값이 공백인 줄은 GFM 값 유지 (제안)

## 다음 작업
- 미확인: 로딩 문구 영어 적용 결과, 원장(ledger) 화면 — 다음 게임 실행 때 확인
- plan.md 1단계: 번역 저장소 (디시 20166 → "가져옴", 최신 GFM과 키 대조)

## 미검증 위험
- (해결) 스크립트 문장 직접 한글은 튕김 → 키+CSV 방식으로 표시 확인
