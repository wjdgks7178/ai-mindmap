# pyproject.toml

> `pyproject.toml`은 **파이썬 프로젝트의 이름·버전·의존성·빌드 방법·도구 설정을 한 곳에 적는 TOML 설정 파일**이다. 패키징 도구, 린터, 타입 검사기가 함께 읽는다.

## 쉽게 말하면
프로젝트의 "명세서 겸 설정 서류철"이다. 앞장에는 이름과 버전, 필요한 재료(의존성), 만드는 방법(빌드)이 있고, 뒤에는 각 도구(포맷터·테스트 도구)가 자기 칸에 설정을 적는다.

## 자세히
(Python Packaging User Guide "Writing your pyproject.toml" 확인)
- 구성 표(table) 네 개:
  - **`[build-system]`**: 항상 두기를 권장. `requires`(빌드에 필요한 패키지, 예 `"setuptools >= 61.0"`)와 `build-backend`(빌드 백엔드 이름, 예 `hatchling.build`).
  - **`[project]`**: 기본 메타데이터. 주요 필드:
    - `name`(필수, 동적 지정 불가; 대소문자 구분 없고 `_`·`-`·`.` 연속은 같다고 취급)
    - `version`(필수지만 `dynamic`으로 자동 생성하는 경우가 많음)
    - `dependencies`(버전 제약·환경 조건 가능), `requires-python`(최소 파이썬 버전, 예 `">=3.8"`)
  - **`[dependency-groups]`**: 테스트·린트 같은 개발용 의존성 묶음.
  - **`[tool]`**: `[tool.black]`, `[tool.pytest.ini_options]`처럼 도구별 설정. 내용은 도구가 정한다.
- **`dynamic`**: 값을 직접 쓰지 않고 빌드 백엔드가 계산(예: Git 태그에서 버전). 채우는 책임은 백엔드에 있다.
- **왜 중요한가**: `requirements.txt`는 설치할 목록일 뿐이지만 `pyproject.toml`은 **프로젝트 정의** 자체다. 최신 도구(uv, Poetry, Hatch 등)는 이 파일을 중심으로 한다(일반 지식).
- AI가 만든 파이썬 프로젝트의 `pyproject.toml`에서 확인할 것: `requires-python`이 실제 코드와 맞는지, 의존성에 사용하지 않는 패키지가 없는지, 도구 설정이 `[tool.*]`에 모여 있는지.
- TOML 문법: `키 = 값`, 문자열은 큰따옴표, 표는 `[이름]`, 들여쓰기에 의미 없음.

## 그림으로 보기
```mermaid
flowchart TD
  P["pyproject.toml"] --> B["[build-system]: 어떻게 빌드"]
  P --> M["[project]: 이름·버전·의존성"]
  P --> D["[dependency-groups]: 개발용 의존성"]
  P --> T["[tool.*]: 도구별 설정"]
```
```mermaid
flowchart LR
  F["pyproject.toml"] --> I["pip/uv가 읽음"]
  F --> L["ruff·black·pytest가 읽음"]
  I --> W["빌드: wheel/sdist"]
```

## 예시
```toml
[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"

[project]
name = "spam-eggs"
version = "2020.0.0"
dependencies = ["httpx"]
requires-python = ">=3.8"

[tool.pytest.ini_options]
addopts = "-q"
```
- 위 예는 공식 가이드의 최소 예시에 `[tool]` 한 칸을 더한 것이다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| pyproject.toml | 프로젝트 정의·빌드·도구 설정 통합 |
| requirements.txt | 설치할 패키지 목록(핀 고정용으로 흔함) |
| setup.py | 옛 방식의 빌드 스크립트(코드 실행형) |
| [YAML·TOML vs JSON](#yaml-toml-vs-json) | TOML 형식 자체의 특징 |
| [YAML 들여쓰기 함정](#yaml-indentation-pitfalls) | TOML엔 없는 문제 |

## 더 읽을거리
- [Writing your pyproject.toml (Python Packaging User Guide)](https://packaging.python.org/en/latest/guides/writing-pyproject-toml/) — 표와 필드, 동적 메타데이터.
