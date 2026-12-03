# 노트북 조사 보고서 (2026-12-03)

- **조사 커밋**: `5a686e09` (Greater-Flavor-Mod, "Sphereling check", 2026-12-02 23:27 -0300) — `origin/master`와 동일
- **데스크톱 작업 기준 커밋**: `3f706937` ("Austrian Occupation of the Danubian Principalities", 2026-12-01 02:04 -0300) — `5a686e09`의 조상 커밋임을 확인
- 조사 범위: `~/projects/Greater-Flavor-Mod` 만 사용 (GFM 원본 작업 파일은 수정하지 않음. `git fetch --shallow-since=2026-05-01`로 이력만 추가, 받은 커밋 592개)
- CSV 파싱 규칙: cp1252로 디코드, `;` 분리, 첫 칸=키, 둘째 칸=영어, 빈 줄·`#` 줄 제외. 파일 순서는 파일명 정렬 순

---

## 1. `.mod` 파일의 replace_path

**`GFM.mod` 의 replace_path 전체 (5개)**

```
replace_path = "history"
replace_path = "events"
replace_path = "decisions"
replace_path = "gfx"
replace_path = "tutorial"
```

- **localisation은 replace_path에 없음.** → 바닐라 `localisation/*.csv`도 함께 로드됨. GFM 쪽에 같은 이름의 파일(`text.csv`, `1.1.csv` 등)이 있으면 그 파일이 바닐라 파일을 대체하지만, 이름이 다른 바닐라 파일의 키는 살아 있음
- 그 밖에: `name = "Greater Flavor Mod"`, `path = "mod/GFM"`, `user_dir = "GFM"`

**서브모드 .mod의 replace_path** (참고)

| 파일 | replace_path |
|---|---|
| GFM Newspapers.mod | `gfx/pictures/news`, `gfx/interface/news` |
| GFM Shattered World.mod | `mod/GFM/history/provinces` (경로가 `mod/`로 시작해 특이함) |
| 나머지 9개 서브모드 | 없음 |

어떤 .mod에도 localisation replace_path는 없음.

---

## 2. localisation CSV 중복 키 (`5a686e09` 기준)

`GFM/localisation/` : CSV 110개, 하위 폴더 없음, 항목 67,497개, 고유 키 65,894개

| 항목 | 수 |
|---|---|
| 중복 키 (2회 이상 정의) | **1,496** |
| 그중 영어가 서로 다른 키 | **974** |
| 서로 다른 파일 사이 중복 | 1,494 (같은 파일 안에서만 중복인 키 2) |
| "먼저 읽은 쪽 우선" vs "나중 쪽 우선"일 때 표시 영어가 달라지는 키 | 969 |
| 대소문자만 다른 키 그룹 (예: `Foo` / `FOO`) | 43 — Vic2가 키 대소문자를 구분하는지는 미확인 |

영어가 다른 중복이 많은 파일 상위: `text.csv` 518, `000_HPM_Misc.csv` 311, `0000Trigori_text.csv` 167, `00_HPM_map.csv` 162, `0000_Sea_Provinces.csv` 118, `00_HPM_countries.csv` 106

### 어느 쪽이 쓰이는가: **먼저 읽은 쪽(파일명 정렬상 앞 파일)이 쓰인다 — 정황 근거, 공식 문서/엔진 코드로는 미확인**

근거 (모두 GFM 저장소 안에서 찾은 것):

1. **커밋 `032c6e1d` (2026-06-18, "1830 Startdate Name")**: 북마크 이름 `1830_NAME`을 바꾸려고 개발자가 `0000Sitka.csv`의 값을 `The 1830 Startdate` → `1830: Liberty Leading the People`로 고쳤음. 같은 키가 `000_HPM_Misc.csv`에도 `1830 Startdate`로 2026-05-02 이전부터 있었고 지금도 그대로임. 정렬상 `0000Sitka.csv`가 `000_HPM_Misc.csv`보다 앞(4번째 글자 `0` < `_`)이므로, 나중 쪽 우선이었다면 이 수정은 게임에 반영되지 않았을 것
2. **커밋 `1bc3909b` (2026-12-03, "Delete duplicate locs")**: 정렬상 가장 앞쪽 파일 중 하나인 `00000_1830 loc.csv`에서 중복 키를 삭제. 삭제된 키 중 다른 파일에도 있던 4개(`ottoman_invasion_jazira_title/desc`, `OTTOSMOSULAGAINTWO/THREE`)는 모두 앞 파일 쪽이 옛 문장이고 뒤 파일(`000_HPM_Misc.csv`, `PagaesLoc.csv`)이 새 문장이었음 → 앞 파일이 새 문장을 가리고 있었기 때문에 지운 것으로 보임
3. 파일명 관행: GFM이 덮어쓰고 싶은 파일에 `0000_`, `000_`, `00_` 접두어를 붙임 (`0000_Sea_Provinces.csv`가 `text.csv`의 해역 이름을 덮는 구조 등). "앞에 오게 만들어야 이긴다"는 전제와 맞음

주의:
- Vic2가 파일을 어떤 정렬로 읽는지(바이트 순 vs 대소문자 무시)는 미확인. 두 정렬 방식으로 계산하면 표시 영어가 달라지는 키가 **14개** 있음 (예: `make_puppet_small`, `make_puppet_small_desc`, `the_meiji_restoration2_desc`). 원인은 `0000mp_traits.csv`처럼 소문자로 시작하는 파일 이름
- 바닐라 localisation과의 중복은 이 노트북에 바닐라 파일이 없어서 조사하지 못함

### 영어가 다른 중복 키 예시 5개

| 키 | 앞 파일 (쓰일 것으로 추정) | 뒤 파일 |
|---|---|---|
| `1830_NAME` | `0000Sitka.csv`:2 `1830: Liberty Leading the People` | `000_HPM_Misc.csv`:2543 `1830 Startdate` |
| `HAW_fascist` | `000_HPM_Misc.csv`:906 `Hawaiian State` | `text.csv`:7353 `Fascists` |
| `PROV1738` | `000_HPM_Misc.csv`:2064 `Zawiyat Masawis` | `00_HPM_map.csv`:300 `al-Jaghbub` |
| `PROV2747` | `0000_Sea_Provinces.csv`:24 `Alboran Sea` | `text.csv`:10797 `Gulf of Almería` |
| `PROV842` | `00_HPM_map.csv`:200 `Pátra` | `text.csv`:9302 `Patras` |

(줄 번호는 파일 내 줄 번호)

### 인코딩 참고
110개 중 2개는 UTF-8: `00_GFM_Terrains.csv`, `USS_l.csv`. 나머지는 cp1252/ASCII로 판정됨

---

## 3. 2026-05-28 전후 커밋

### 2026-05-20 ~ 2026-06-05 커밋 (작성일 기준, 최신순)

| 커밋 | 날짜 | 작성자 | 메시지 | localisation 변경 |
|---|---|---|---|---|
| c1ecaa2a | 06-05 | Pagaes | Not a Kaiserreich Reference | ○ |
| cafd8a72 | 06-05 | Pagaes | Changes | |
| ff57d1a7 | 06-04 | Pagaes | Update PagaesLoc.csv | ○ |
| 30d2b902 | 06-04 | Pagaes | Update GRE - Greece.txt | |
| 3249a7c9 | 06-04 | Pagaes | fixes | |
| dbb2a2bc | 06-04 | Pagaes | wrong id | |
| 8626e0dd | 06-04 | Pagaes | Update 1830_GFM_RUS.txt | |
| 283860d3 | 06-04 | Pagaes | PLC antics | ○ |
| e4114efc | 06-03 | Pagaes | Delete ROM_Fluff.txt | |
| 09b48924 | 06-02 | Pagaes | Update PagaesLoc.csv | ○ |
| 1360659f | 06-02 | Pagaes | Great Theatre of Moldavia | ○ |
| f934c474 | 06-02 | Pagaes | Wallachian Revolution followup | ○ |
| b6c3e8b2 | 06-02 | Pagaes | Merge branch 'master' | |
| 28754ca9 | 06-02 | LeSneakyDeer | Germanization | |
| 45c0e8bd | 06-02 | Pagaes | loc stuff | ○ |
| 844dff31 | 06-02 | Pagaes | 4th Russia | ○ |
| c9e08f54 | 06-01 | Saint Karl Marx | Finally solved the troublesome Texan core issue | |
| de06a811 | 06-01 | Saint Karl Marx | Hui primary culture for XBI | |
| c1408051 | 05-31 | Pagaes | So sleepy | ○ |
| 20252d78 | 05-31 | Pagaes | Ulama | |
| 71377caf | 05-31 | Pagaes | Flavor for the TCA | ○ |
| b1516c89 | 05-30 | Pagaes | Blergh | ○ |
| 25348ac1 | 05-29 | Saint Karl Marx | No longer MIT becomes NGF | |
| 4d4a2a4e | 05-29 | Saint Karl Marx | Fixed balochistan no core bug | |
| **a18eb5f4** | **05-28** | Pagaes | Historical Chechnya-Dagestan unification | ○ |
| dd1e713b | 05-27 | Pagaes | Ossetia is dead | ○ |
| b5e29f10 | 05-26 | Pagaes | Ossetia Blues - Subject to change | ○ |
| 5438b9ff | 05-24 | Pagaes | Update FlavourMod_Romania.txt | |
| d7b599b2 | 05-24 | Pagaes | Accurate Danubian Principalities | ○ |
| d05cf742 | 05-23 | Pagaes | Update V2ME Cleanup (GFM).txt | |
| 2b60695c | 05-23 | Pagaes | Home Islands Dominions + Cornwall | ○ |
| 0440fcb7 | 05-23 | Pagaes | Update Poland-Lithuania.txt | |
| f7b9a456 | 05-22 | Pagaes | Desaturated it a bit | |
| e77ce005 | 05-22 | Pagaes | French PLC | ○ |
| dcfe27b5 | 05-22 | Saint Karl Marx | USA won't lose its core to CRB | |
| d88f3cc7 | 05-22 | Saint Karl Marx | MEX Core Removal sanity check | |
| c8c7c683 | 05-20 | sarifzx | Update American States_d.txt | |
| 8d20e837 | 05-20 | Pagaes | Merge branch 'master' | |
| 1f1a71e8 | 05-20 | Pagaes | Update GREFlavor.txt | |
| 96e370c1 | 05-20 | sarifzx | Tweaking decision for American or British Aceh | |
| 5ebb70f0 | 05-20 | Saint Karl Marx | Remove duplicate cultures | |

2026-05-28 당일 커밋은 `a18eb5f4` 하나. 한글 패치가 정확히 어느 커밋 기준인지는 **미확인** (패치 쪽 정보 필요).

### 그 시점 대비 현재(`5a686e09`) CSV 영어 변경

기준을 `a18eb5f4`(05-28 마지막 커밋)로 둔 결과. (파일, 키) 쌍 단위로 비교:

| 기준 커밋 | 영어 변경 | 키 추가 | 키 삭제 |
|---|---|---|---|
| c8c7c683 (05-20 마지막) | 209 | 819 | 43 |
| dd1e713b (05-27) | 210 | 802 | 43 |
| **a18eb5f4 (05-28)** | **210** | **801** | **43** |
| c1ecaa2a (06-05 마지막) | 213 | 785 | 43 |

- 키 단위(먼저 읽은 파일의 값 기준)로 보면 `a18eb5f4` → 현재: 영어 변경 215, 추가 791, 삭제 42
- `a18eb5f4` 이후 파일 추가: `000000_All_Hail_Liberia.csv` 1개, 삭제 없음
- 참고 `git diff --shortstat a18eb5f4 5a686e09 -- GFM/localisation`: 29 files changed, 1045 insertions(+), 285 deletions(-) (그 사이 커밋 532개)
- 05-20~06-05 중 어느 커밋을 기준으로 잡아도 영어 변경 수는 209~213으로 큰 차이 없음

---

## 4. events/, decisions/ 의 따옴표 직접 문장

판정 기준:
- `title|desc|name = "..."` 형태 (주석 `#` 뒤 제외)
- 따옴표 안 값이 localisation 키(대소문자 무시)와 일치하면 키로 보고 제외 → 15,262건
- 공백이 없는 값은 문장이 아닌 것으로 보고 제외 → 1,237건 (전부 events. 누락된 키이거나 한 단어 문자열일 수 있음)
- 바이트 판정은 파일 원본 바이트 기준

| 항목 | 건수 |
|---|---|
| 직접 쓴 문장 (전체) | **13,585건 / 13,581줄** (219개 파일) |
| └ events | 13,560건 (title 4,200 / desc 1,815 / name 7,545) |
| └ decisions | 25건 (전부 `name`) |
| 0x80 이상 바이트가 든 줄 | **1,569줄** (events 1,567 / decisions 4) |
| └ 그중 `§`(0xA7 색상 코드)·`¤`(0xA4)만 있는 줄 제외 | 363줄 |

블록별 분류 (번역 대상 성격 파악용):

| 위치 | 건수 |
|---|---|
| events `option` 의 `name` (선택지 문구) | 7,207 |
| events `country_event` 의 `title` | 4,181 |
| events `country_event` 의 `desc` | 1,810 |
| events `province_event` 의 `title` / `desc` | 19 / 5 |
| `define_general` / `define_admiral` 의 `name` (인명) | events 338, decisions 25 |

**decisions의 25건은 모두 장군·제독 이름**(예: `name = "Robert E. Lee"`)이며 결정 제목/설명 문장은 없음.

### 0x80 이상 바이트 예시 5개

| 파일:줄 | 필드 | 값 (cp1252 디코드) |
|---|---|---|
| events/1830_GFM_ARG.txt:60 | name | `La Plata shall be centralized! §BPlay as the Unitarians§W` |
| events/1830_GFM_ARG.txt:215 | title | `José María Paz Captured` |
| events/1830_MEX_Events.txt:612 | name | `Antonio López de Santa Anna` |
| events/FlavourMod_Romania.txt:664 | title | `Alexandru Ioan Cuza — The Prince of Moldavia?` |
| events/Volcanoes.txt:97 | title | `The Eruption of Mont Pelée` |

### 주의: UTF-8로 저장된 이벤트 파일
`events/` 중 5개 파일이 UTF-8: `1830_GFM_DAI.txt`, `1830_GFM_central_america.txt`, `Ethiopia.txt`, `Goods.txt`, `PORFlavor.txt`.
cp1252로 읽으면 `Â§B`, `MorazÃ¡n`, `40000Â¤` 처럼 깨짐 (위 1,569줄 중 10줄). 게임에서도 깨져 보일 가능성이 있음(미확인).

---

## 5. `3f706937` → `5a686e09` 변경 파일

커밋 14개: 7d8c743e, 5da14ad8, 93cd3053, 1bc3909b, f08b580f, a1cfc31e, d7b5c902, 62475e8e, 16f1f21a, bd52246a, b27e0910, 054d1c16, 100811a1, 5a686e09

변경 파일 13개 (`git diff --stat 3f706937 5a686e09`):

| 파일 | 변경 |
|---|---|
| GFM/decisions/Crimean War.txt | 144 (대부분 삭제) |
| GFM/events/CrimeanWar.txt | 197 |
| GFM/events/ENGFlavor.txt | 2 |
| GFM/events/Russo-Japanese War .txt | 6 |
| GFM/gfx/flags/BFR_communist.tga | 바이너리 (3188 → 6254 bytes) |
| GFM/gfx/pictures/decisions/peace_concluded.dds | 바이너리 신규 |
| GFM/gfx/pictures/events/congress_of_paris.dds | 바이너리 신규 |
| GFM/gfx/pictures/events/siege_of_sevastopol.dds | 바이너리 신규 |
| GFM/localisation/000000_All_Hail_Liberia.csv | +25 (신규 파일) |
| GFM/localisation/00000_1830 loc.csv | 4 |
| GFM/localisation/00_HPM_events.csv | 8 |
| GFM/localisation/00_HPM_wargoals.csv | 15 |
| GFM/localisation/PagaesLoc.csv | 10 |

localisation 영향 ((파일, 키) 기준): 영어 변경 10, 키 추가 36, 삭제 0.

- `00000_1830 loc.csv`는 `7d8c743e`("Loc improvements")에서 884줄이 추가됐다가 `1bc3909b`("Delete duplicate locs")에서 다시 삭제되어, 두 커밋 사이 순변경은 4줄뿐
- 신규 `000000_All_Hail_Liberia.csv`는 정렬상 맨 앞 파일이므로, 2번의 추정(먼저 읽은 쪽 우선)이 맞다면 다른 파일의 같은 키를 덮게 됨

---

## 미확인 사항 정리

- Vic2 중복 키 우선순위: GFM 커밋 이력상 "먼저 읽은 쪽 우선"으로 보이나 공식 근거는 없음
- Vic2 파일 읽기 정렬 방식(대소문자 구분 여부) — 14개 키 결과가 달라짐
- 키 대소문자 구분 여부 — 43개 그룹이 영향
- 한글 패치(2026-05-28)의 정확한 기준 커밋
- 바닐라 localisation과의 중복 (바닐라 파일 없음)
