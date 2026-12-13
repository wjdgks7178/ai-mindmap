# fzf (터미널 퍼지 검색 도구)

> **fzf**는 목록을 입력받아 **타이핑하는 즉시 퍼지(대충 맞는) 검색으로 걸러 주고, 고른 항목을 출력**하는 명령줄 도구다. 파일 찾기, 명령 기록 검색, git 브랜치 선택 등 터미널 작업을 빠르게 하며, 코딩 에이전트가 쓰는 검색 도구 모음에도 자주 등장한다.

## 쉽게 말하면
도서관 검색대에 글자를 몇 개만 쳐도 비슷한 책 제목이 바로 줄어들어 보이고, 엔터로 고르면 그 책의 위치가 알려지는 것이다. 철자를 정확히 몰라도 "ctrl rnk" 정도만 쳐도 찾는다.

## 자세히
(fzf GitHub README를 2026-12-13에 읽었다. 페이지에서 현재 버전 번호는 확인하지 못했고 저작권 표기는 2013–2026이다.)
- **정체(README)**: 범용 명령줄 **퍼지 파인더**이자 대화형 터미널 도구 모음. 표준 입력에서 목록을 읽고, 대화식으로 걸러 낸 뒤, 선택한 것을 표준 출력으로 낸다. **단일 바이너리**로 배포된다.
- **기본 사용(README)**
  - 파이프: `find * -type f | fzf > selected`
  - 파이프 없이 실행하면 현재 디렉터리를 탐색: `vim $(fzf)`
  - 이동 `CTRL-K/J`(또는 `CTRL-P/N`), 선택 `Enter`, 종료 `CTRL-C`·`CTRL-G`·`ESC`, 다중 선택 `-m`과 `TAB`.
- **셸 키 바인딩(셸 통합 후)**: `CTRL-T` 파일·디렉터리 경로를 명령줄에 붙이기, `CTRL-R` 명령 기록에서 선택, `ALT-C` 선택한 디렉터리로 `cd`.
- **검색 문법(기본 확장 검색 모드)**: `sbtrkt` 퍼지 일치, `'wild` 정확히 일치, `^music` 시작, `.mp3$` 끝, `!fire` 포함하지 않음, `|`로 OR(예: `^core go$ | rb$ | py$`).
- **미리보기(README)**: `fzf --preview 'cat {}'`처럼 선택 중인 줄에 대해 명령을 실행해 보여 준다(`{}`는 현재 줄). `--preview`를 `$FZF_DEFAULT_OPTS`에 넣지 말라고 경고한다(파일 목록에서만 의미가 있어서).
- **ripgrep 연동(README)**: `--disabled`와 `change` 이벤트에 `reload`를 묶어 입력할 때마다 ripgrep을 다시 실행하고, 결과를 선택하면 해당 줄로 편집기를 연다(`enter:become(vim {1} +{2})`).
- **설치(README)**: Homebrew `brew install fzf`, 리눅스 패키지 관리자, 윈도우의 Chocolatey·Scoop·Winget·MSYS2, 저장소 clone 후 `install` 스크립트, 릴리스 바이너리. 설치 후 셸 통합을 설정 파일에 추가한다(`eval "$(fzf --bash)"` 또는 `source <(fzf --zsh)`).
- **AI 코딩 환경에서(해석)**: 에이전트가 대형 저장소에서 파일·심볼을 찾을 때 grep/ripgrep과 함께 쓰이고, 사람이 에이전트의 작업 기록·파일을 빠르게 찾아 열 때도 유용하다. 퍼지 검색은 오타에 관대하지만 정확한 문자열 보장은 grep이 낫다.

## 그림으로 보기
```mermaid
flowchart LR
  L["목록 입력<br/>find, git branch, history"] --> F["fzf 대화형 필터"]
  F --> S["선택한 항목 출력"]
  S --> N["다음 명령에 전달"]
```
```mermaid
flowchart TD
  K["검색어"] --> A["퍼지: sbtrkt"]
  K --> B["정확: 'wild"]
  K --> C["접두 ^music / 접미 .mp3$"]
  K --> D["제외 !fire"]
```

## 예시
```bash
# 파일을 퍼지로 골라 열기, 오른쪽에 미리보기
vim $(fzf --preview 'head -50 {}')

# git 브랜치 골라 체크아웃
git checkout $(git branch | fzf)
```
- ripgrep 결과를 실시간으로 걸러 선택한 줄에서 편집기를 열 수 있다.
- 교육 소재: 터미널에서 같은 파일을 grep과 fzf로 각각 찾아 보며 정확 검색과 퍼지 검색의 차이를 체험.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| grep / ripgrep | 정확한 패턴으로 내용을 검색. fzf는 목록을 대화식으로 퍼지 필터 |
| [퍼지 매칭](#fuzzy-matching) | 대충 맞는 것을 찾는 알고리즘 개념. fzf는 그 도구 |
| [n-gram 색인](#n-gram-index) | 대규모 문자열 후보를 줄이는 색인 방법 |
| 임베딩 검색 | 의미 기반. fzf는 글자 기반 |

## 더 읽을거리
- [fzf (GitHub)](https://github.com/junegunn/fzf) — 사용법·검색 문법·ripgrep 연동·설치(직접 읽음).
