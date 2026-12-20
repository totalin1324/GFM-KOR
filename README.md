# GFM Korean

Victoria II 모드 [Greater Flavor Mod](https://github.com/Historical-Expansion-Mod/Greater-Flavor-Mod)(GFM)의 한국어 번역입니다. 원본 GFM 위에 얹어 쓰는 모드로, 원본과 달라진 파일만 담습니다.

- 기준 원본: GFM 커밋 `856a1727` (2026-12-20)
- 서브모드 Fantasy Formables, Fluff Decisions, Unofficial Patch도 한글판이 따로 있습니다

> 내려받기: [Releases](https://github.com/totalin1324/GFM-KOR/releases)에서 zip을 받습니다(본편 `GFM_Korean.zip`, 서브모드를 쓰면 그 한글판 zip도).

## 필요한 것

- 원본 "Greater Flavor Mod"(서브모드를 쓰면 원본 서브모드도)
- 바닐라 한글 패치의 DLL(`lua51.dll`, `lua51_ori.dll`). 한글 출력을 이 DLL이 맡습니다

## 설치

zip을 게임 폴더의 `mod/`에 풀면 아래가 들어갑니다.

| 모드 | 폴더 | 런처 이름 | 의존 |
|---|---|---|---|
| 본편 | `GFM_Korean/`, `GFM_Korean.mod` | GFM Korean | Greater Flavor Mod |
| Fantasy Formables | `GFM Korean Fantasy Formables/`, `.mod` | GFM Korean Fantasy Formables Submod | 원본 GFM, 원본 Fantasy Formables, GFM Korean |
| Fluff Decisions | `GFM Korean Fluff Decisions/`, `.mod` | GFM Korean Fluff Decisions Submod | 원본 GFM, 원본 Fluff Decisions, GFM Korean |
| Unofficial Patch | `GFM Korean Patch v3.05/`, `.mod` | GFM Korean Unofficial Patch | 원본 GFM, 원본 GFM Unofficial Patch, GFM Korean |

런처에서 원본 "Greater Flavor Mod"와 "GFM Korean"을 함께 켭니다. 서브모드는 원본 서브모드와 그 한글판을 같이 켭니다. 세이브는 원본과 같은 `GFM` 폴더를 씁니다. Unofficial Patch 한글판은 비공식 패치 3.05(게임 폴더의 `dinput8.dll` 등)를 깐 경우에만 씁니다.

## 출처

- 번역 대부분과 한글 폰트: 디시인사이드 빅토리아 갤러리 GFM 한글 패치
- 용어집·한글 폰트: 바닐라 한글 패치(유캎 한패)
- 원본 모드: Greater Flavor Mod 제작진

디시 패치 이후 바뀌거나 빠진 문장, 이벤트 스크립트에 영어로 박혀 있던 문장은 새로 번역했습니다.

## 저장소

- `tm/`: 번역 저장소. 파일·키마다 영어 원문 해시와 한글을 담은 TSV
- `tools/`: 빌드(`build.py`)와 번역·검토·검사 도구
- `glossary/`: 용어집
- `docs/`: 계획·결정·작업 기록

직접 빌드하려면 GFM 원본 저장소가 `~/projects/Greater-Flavor-Mod`에, 디시 패치 압축 파일이 `sources/`에 있어야 합니다(저장소에는 없음). `python3 tools/build.py`가 `build/`에 모드 폴더를 만듭니다.

## 면책·라이선스

- Paradox Interactive, Greater Flavor Mod 제작진과 관계없는 개인 번역입니다
- 원문과 게임 글은 원작자의 것입니다. 번역에 쓴 디시 패치 번역·한글 폰트, 바닐라 한글 패치 용어집·폰트도 각 제작자의 것입니다
- 디시 패치 이후 새로 번역한 문장은 대부분 AI 번역입니다. 오역이나 화면에서 잘리는 글이 있을 수 있습니다
- `tools/`의 도구 코드만 [MIT 라이선스](LICENSE)입니다. 번역문·폰트·모드 파일은 여기에 포함되지 않습니다
