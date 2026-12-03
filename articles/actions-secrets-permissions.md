# Actions 시크릿과 permissions

> GitHub Actions에서 워크플로가 쓰는 **자동 발급 토큰(`GITHUB_TOKEN`)의 권한을 `permissions`로 최소화**하고, 비밀값은 **Secrets**로만 주입하는 설정이다. 워크플로가 탈취·오남용돼도 피해 범위를 좁힌다.

## 쉽게 말하면
임시 직원에게 건물 **마스터키** 대신 **그날 필요한 방만 열리는 일회용 카드**를 주는 것이다. 카드에는 "3층 회의실 읽기 전용"처럼 권한이 적혀 있다.

## 자세히
(출처: GitHub 문서 "Automatic token authentication", 그리고 이전에 읽은 "Using secrets in GitHub Actions". 2026-12-03 확인. 문서가 기본 권한 수준은 설명하지 않아 이 글에서도 다루지 않는다.)
- **`GITHUB_TOKEN`**: 워크플로 실행마다 **자동으로 생성**되는 토큰. `${{ secrets.GITHUB_TOKEN }}`으로 참조하며, 워크플로가 명시적으로 넘기지 않아도 액션은 `github.token` 컨텍스트로 읽을 수 있다.
- **`permissions` 키**: 워크플로 또는 **잡(job) 수준**에서 설정해 토큰이 **필요한 권한만** 갖게 한다. 문서는 "필요한 최소한의 접근"을 부여하라고 한다. 예: `contents: read`, `issues: write`(전체 권한 이름 목록은 워크플로 문법 문서 참조).
```yaml
jobs:
  open-issue:
    runs-on: ubuntu-latest
    permissions:
      contents: read
      issues: write
    steps:
      - run: gh issue create --repo ${{ github.repository }} --title "Issue title" --body "Issue body"
        env:
          GH_TOKEN: ${{ secrets.GITHUB_TOKEN }}
```
- **토큰이 부족할 때**: 필요한 접근을 토큰이 못 주면 **GitHub App 설치 토큰**이나 저장소 시크릿에 저장한 **개인 액세스 토큰**을 쓴다.
- **Secrets(복습)**: 비밀값은 `${{ secrets.NAME }}`으로 주입하고, 포크에서 시작된 워크플로에는 전달되지 않는다 → [CI 시크릿 다루기](#secrets-in-ci).
- **잡마다 최소 권한(일반론)**: 빌드 잡은 읽기만, 배포 잡만 쓰기 권한, 클라우드 인증에는 장기 키 대신 OIDC(`id-token: write`). 제3자 액션은 신뢰할 수 있는 것만, 가능하면 버전을 커밋 SHA로 고정한다.
- **AI 에이전트 맥락(일반론)**: AI 리뷰 봇이나 코딩 에이전트가 PR에 코멘트만 달면 되는 경우 `pull-requests: write`만 주고 `contents: write`는 주지 않는다 → [AI PR 리뷰 자동화](#ai-pr-review).

## 그림으로 보기
```mermaid
flowchart LR
  W["워크플로 실행"] --> T["GITHUB_TOKEN 자동 생성"]
  T --> P["permissions로 권한 축소<br/>contents: read"]
  P --> J["잡 실행"]
```
```mermaid
flowchart TD
  A["광범위한 토큰"] --> X["워크플로 탈취 시 쓰기·삭제 가능"]
  B["최소 권한 토큰"] --> OK["피해 범위 제한"]
```

## 예시
- 린트 잡: `permissions: { contents: read }`만.
- PR에 코멘트를 다는 잡: `permissions: { contents: read, pull-requests: write }`.
- 교육 활동: 같은 워크플로를 권한 없이 돌렸을 때 이슈 생성이 403으로 막히는지 확인.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| `GITHUB_TOKEN` | 실행마다 자동 발급되는 저장소 범위 토큰 |
| Secrets | 직접 저장하는 비밀값(PAT·API 키) |
| `permissions` | 토큰이 가질 권한을 줄이는 설정 |
| OIDC | 장기 키 없이 클라우드 인증 |
| [CI 시크릿 다루기](#secrets-in-ci) | 시크릿 취급 전반 |

## 더 읽을거리
- [GitHub — Automatic token authentication](https://docs.github.com/en/actions/security-for-github-actions/security-guides/automatic-token-authentication) — GITHUB_TOKEN과 permissions 예(열어서 확인).
