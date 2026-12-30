# GITHUB_TOKEN permissions

> GitHub Actions가 잡(job)마다 자동으로 발급하는 임시 토큰 `GITHUB_TOKEN`의 **권한 범위를 워크플로 파일의 `permissions:` 키로 직접 줄이는** 설정이다. 하나라도 지정하면 나열하지 않은 권한은 모두 `none`이 된다.

## 쉽게 말하면
공사 현장 출입증을 작업마다 새로 주는데, 기본 출입증이 모든 층을 열 수 있다면 위험하다. `permissions:`는 "이 작업자는 3층 읽기만"처럼 출입증에 허용 층을 적는 칸이다. 작업이 끝나면 출입증은 자동으로 사라진다.

## 자세히
(GitHub Docs의 "GITHUB_TOKEN" 개념 페이지, "Automatic token authentication", 워크플로 문법의 `permissions` 절 앞부분(전체 중 첫 10만 자)을 직접 읽었다. 저장소·조직의 기본 권한 설정은 읽은 범위에 없었다.)
- **발급과 수명**: 잡이 시작될 때마다 고유한 토큰이 만들어진다. Actions를 켤 때 설치되는 GitHub 앱의 설치 액세스 토큰이며 **그 워크플로가 있는 저장소로 범위가 한정**된다. 잡이 끝나거나 최대 수명(GitHub 호스트 러너는 최대 6시간, 자체 호스팅 러너는 갱신해 최대 24시간)이 지나면 만료된다.
- **사용**: `${{ secrets.GITHUB_TOKEN }}` 또는 `github.token` 컨텍스트. 명시적으로 넘기지 않아도 액션이 읽을 수 있으므로 권한을 최소로 줄이라고 권한다.
- **`permissions` 키**: 워크플로 최상위(모든 잡에 적용)와 `jobs.<id>.permissions`(잡별)에 둘 수 있다. 범위는 `actions`, `contents`, `id-token`, `issues`, `packages`, `pages`, `pull-requests`, `security-events`, `statuses` 등이며 값은 `read`·`write`·`none`(write는 read 포함). `id-token`은 write/none만. **하나라도 쓰면 나머지는 none**. `read-all`, `write-all`, `{}`(전부 끔)도 있다.
- **계산 순서**: 저장소·조직·엔터프라이즈 기본값 → 워크플로 수준 → 잡 수준. 잡 수준이 마지막에 적용된다.
- **포크·특수 이벤트**: 포크의 풀 리퀘스트는 읽기 권한은 조정 가능하나 쓰기는 보통 불가(관리자가 설정으로 허용 가능). `pull_request_target`은 읽기·쓰기 권한을 받고, Dependabot이 일으킨 실행은 기본 읽기 전용이다.
- **관련 동작**: `GITHUB_TOKEN`이 일으킨 이벤트는 대체로 새 워크플로를 시작하지 않아 재귀를 막는다(`workflow_dispatch`·`repository_dispatch` 예외).
- **필요 권한 부족 시**: GitHub 앱 설치 토큰이나 시크릿에 넣은 개인 액세스 토큰을 쓰라고 안내한다. 이 경우 권한이 더 넓으므로 신중히.

## 그림으로 보기
```mermaid
flowchart TD
  J["잡 시작"] --> T["GITHUB_TOKEN 발급<br/>이 저장소 범위"]
  T --> P["기본값 → 워크플로 permissions → 잡 permissions"]
  P --> U["단계들이 토큰으로 API 호출"]
  U --> X["잡 종료 시 만료"]
```
```yaml
# 최소 권한 예
permissions:
  contents: read        # 나머지는 모두 none
jobs:
  comment:
    permissions:
      pull-requests: write   # 이 잡만 PR 코멘트 쓰기
```

## 예시
- 테스트만 하는 워크플로는 `permissions: contents: read`로 충분하다.
- 이슈를 여는 잡은 `issues: write`만 준다(문서 예제와 같다).
- 교육 활용: 기존 워크플로를 보고 "이 잡에 정말 필요한 권한은 무엇인가"를 표로 줄여 보는 실습.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| GITHUB_TOKEN | 잡마다 자동 발급, 저장소 한정, 자동 만료 |
| 개인 액세스 토큰(PAT) | 사람 계정 권한, 수명 길고 범위가 넓을 수 있음 |
| [잡별 최소 권한](#per-job-least-privilege) | 이 설정을 잡 단위로 나누는 설계 |
| `permissions: write-all` | 모든 권한. 거의 쓰지 말아야 함 |

## 더 읽을거리
- [GITHUB_TOKEN — GitHub Docs](https://docs.github.com/en/actions/concepts/security/github_token) — 발급·수명(직접 읽음).
- [Workflow syntax — permissions](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#permissions) — 범위·값·계산 순서(직접 읽음, 앞부분만).
- [Automatic token authentication](https://docs.github.com/en/actions/security-for-github-actions/security-guides/automatic-token-authentication) — 사용법과 예제(직접 읽음).
