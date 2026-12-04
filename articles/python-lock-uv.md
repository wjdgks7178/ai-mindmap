# uv 락파일

> 파이썬 패키지 관리자 uv가 만드는 `uv.lock`. 프로젝트의 의존성을 해결한 결과를 기록해, 누가 어디서 설치해도 같은 버전이 설치되게 한다. npm의 `package-lock.json`과 같은 역할이다.

## 쉽게 말하면
요리 레시피에 "재료 이름"만 적는 대신 "어느 가게의 몇 월 몇 일산 어느 제품"까지 적어 두는 것이다. 이 레시피(uv.lock)를 따르면 누가 해도 같은 맛(같은 환경)이 나온다.

## 자세히
(출처: uv 공식 문서 "Locking and syncing"을 열어 확인, 2026-12-04. 이 페이지에는 크로스 플랫폼(유니버설) 락파일 설명이 없어 다루지 않는다. 옵션은 버전에 따라 달라질 수 있다.)
- **`uv.lock`**: 프로젝트의 해결된 의존성을 기록하는 락파일. `uv lock`이 만들거나 갱신하고, `uv sync`가 그중 일부를 프로젝트 환경에 설치한다.
- **자동 동작**: `uv run`은 명령을 실행하기 전에 프로젝트를 락하고 동기화한다. `uv tree`처럼 락파일을 읽는 명령도 먼저 갱신한다.
- **`--locked` vs `--frozen`(문서)**
  - `--locked`: 락파일이 오래되었으면 갱신하지 않고 **오류**를 낸다.
  - `--frozen`: 프로젝트 메타데이터와 맞는지 확인하지 않고 락파일을 **그대로** 쓴다.
  - `--no-sync`(`uv run`): 환경 동기화를 건너뛴다.
- **CI 검사**: `uv lock --check`(= `--locked`)는 `pyproject.toml`이 락파일에 반영되지 않은 방식으로 바뀌면 실패한다. uv는 새 상류 패키지 릴리스를 "락파일이 오래됨"으로 보지 않으므로 업그레이드는 명시적으로 `uv lock --upgrade`.
- **`uv sync` 세부**: 기본이 **정확한 동기화**로 설치 대상이 아닌 패키지를 제거한다(`--inexact`로 유지). extras는 `--extra`/`--all-extras`, 개발 그룹은 `--no-dev`·`--group` 등. 프로젝트는 편집 가능(editable) 모드로 설치된다.
- **npm과의 대응(제안)**: `uv lock` ≈ 락파일 갱신(`npm install`), `uv sync --locked` ≈ 엄격 설치(`npm ci`)([npm ci](#npm-ci)). CI에서는 `--locked`로 불일치를 잡는다.
- **에이전트 시사점**: AI가 의존성을 추가한 PR은 `uv.lock` 변경을 함께 커밋하고, CI는 `uv lock --check`로 검증한다([락파일 diff 리뷰](#lockfile-diff-review)).

## 그림으로 보기
```mermaid
flowchart TD
  P["pyproject.toml 의존성 선언"] --> L["uv lock → uv.lock 생성·갱신"]
  L --> S["uv sync: 환경에 설치"]
  L --> C["CI: uv lock --check 로 불일치 검사"]
```
```mermaid
flowchart LR
  LK["--locked: 오래되면 오류"] --- FR["--frozen: 확인 없이 그대로 사용"]
```

## 예시
```bash
uv add requests          # pyproject.toml과 uv.lock을 함께 갱신
uv lock --check          # CI: 락파일이 최신인지 검사
uv sync --locked         # 락파일 그대로 설치, 오래되면 실패
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| uv.lock | 해결된 의존성 기록 |
| pyproject.toml | 사람이 쓰는 의존성 선언 |
| [npm ci](#npm-ci) | JS 쪽의 엄격 설치 명령 |
| [락파일 diff 리뷰](#lockfile-diff-review) | 락파일 변경 검토 |

## 더 읽을거리
- [Locking and syncing (uv Docs)](https://docs.astral.sh/uv/concepts/projects/sync/) — uv lock, --locked, --frozen(열어서 확인).
