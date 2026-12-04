# git diff --stat 개요

> `git diff --stat`은 **변경된 파일과 줄 수만 요약**해 보여 준다. AI가 만든 변경을 리뷰하기 전에, 범위가 요청과 맞는지 몇 초 만에 가늠하는 첫 단계다.

## 쉽게 말하면
이삿짐센터가 짐을 풀기 전에 "방 3개에서 박스 40개"라는 목록부터 보는 것과 같다. 엉뚱한 방의 짐이 섞여 있는지 먼저 알 수 있다.

## 자세히
(출처: Git 공식 문서 git-diff, 2026-12-04 열어 확인.)
- **`--stat`**: 파일마다 한 줄과 변경 그래프를 보여 주는 diffstat.
- **`--shortstat`**: `--stat`의 마지막 줄만. 변경 파일 수와 추가·삭제 줄 수 합계.
- **`--numstat`**: 파일별 추가·삭제 줄 수를 탭으로 구분한 숫자로, 기계 처리용이다. 바이너리 파일은 `-` 두 개로 나온다.
- **`--name-only` / `--name-status`**: 변경 파일 경로만, 또는 상태 문자(A 추가, M 수정, D 삭제, R 이름 변경 등)와 경로.
- **AI 리뷰에서의 쓰임(해석)**: ① 요청과 무관한 파일(설정·락 파일·테스트 삭제)이 섞였는지 ② 줄 수가 예상보다 큰지 ③ 테스트 파일이 변경됐는지를 본다. 이상하면 본문 diff를 읽기 전에 AI에게 이유를 묻는다.
- **명령 예**: `git diff --stat main...HEAD`는 분기 이후 변경, `git diff --stat`은 작업 트리 변경을 보여 준다.

## 그림으로 보기
```mermaid
flowchart LR
  A["AI 작업 완료"] --> B["git diff --stat"]
  B --> C{"범위가 요청과 맞나?"}
  C -->|"예"| D["본문 diff 읽기"]
  C -->|"아니오"| E["이유 질문·되돌리기"]
```
```mermaid
flowchart TD
  G["git diff 옵션"] --> S["--stat 사람용 요약"]
  G --> SS["--shortstat 합계 한 줄"]
  G --> N["--numstat 기계용"]
  G --> NS["--name-status 상태 문자"]
```

## 예시
```
$ git diff --stat main...HEAD
 src/auth.ts       | 12 ++++--
 tests/auth.test.ts |  3 +-
 package-lock.json | 480 +++++++
 3 files changed, ...
```
- "로그인 메시지만 고쳐 달라"고 했는데 락 파일이 480줄 바뀌었다면 의존성 변경을 따져 본다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| `--stat` | 파일별 요약 그래프 |
| `--shortstat` | 합계 한 줄 |
| `--numstat` | 스크립트용 숫자 |
| [한 PR 한 목적](#one-pr-one-purpose) | 범위를 목적별로 나누는 습관 |

## 더 읽을거리
- [git-diff 공식 문서](https://git-scm.com/docs/git-diff) — stat 계열 옵션 설명(열어 확인).
