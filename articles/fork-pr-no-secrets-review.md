# 포크 PR과 리뷰 한계

> 공개 저장소에서 **포크한 사람이 올린 PR에는 GitHub가 시크릿을 주지 않는다.** 그래서 API 키가 필요한 AI 리뷰 워크플로는 포크 PR에서 돌지 못하고, 같은 저장소의 브랜치에서 올린 PR에서만 돈다.

## 쉽게 말하면
남의 집에서 보내온 편지를 열 때 금고 열쇠를 같이 주지는 않는다. 편지 속 지시가 열쇠를 훔치는 내용일 수 있기 때문이다. GitHub는 낯선 사람의 PR을 실행할 때 비밀 열쇠를 아예 빼 둔다.

## 자세히
(Claude Code 공식 문서와 GitHub Docs 두 곳을 직접 읽었다.)
- **문서의 설명**: Claude Code 문서는 공개 저장소에서 "GitHub가 **포크 PR이 트리거한 실행에는 시크릿을 주지 않아서**" 리뷰가 **같은 저장소 브랜치의 PR에서만** 동작한다고 적는다.
- **GitHub의 토큰 규칙**: 포크 PR의 `GITHUB_TOKEN`은 읽기 권한을 조정할 수 있어도 쓰기는 보통 불가하며 관리자가 설정으로 쓰기 토큰을 허용할 수 있다. 반면 `pull_request_target` 이벤트는 읽기·쓰기 권한을 받는다([GITHUB_TOKEN permissions](#github-token-permissions)).
- **함정**: 포크 PR에서도 리뷰가 돌게 하려고 `pull_request_target`으로 바꾸고 PR 코드를 체크아웃해 AI에게 읽히면 **시크릿과 쓰기 권한을 가진 실행에서 남이 쓴 코드·텍스트가 다뤄진다.** 프롬프트 주입이나 악성 스크립트로 비밀이 새거나 저장소가 변조될 위험이 있다. 문서는 이 방법을 권장하지 않으며, 안전하게 하려면 신뢰 경계를 따로 설계해야 한다(해석).
- **대안(제안)**
  1. 포크 PR은 AI 리뷰를 건너뛰고, 유지 관리자가 검토 후 같은 저장소 브랜치로 옮겨 올려 리뷰를 돌린다.
  2. 시크릿이 없는 단계(코드 수집)와 AI 호출 단계를 분리하고 AI 호출은 신뢰된 이벤트에서만 한다.
  3. 비공개 저장소나 사내 포크는 이 제한이 덜하다.
- **사용자가 알아야 할 점**: 리뷰가 안 달리는 PR이 있다면 오류가 아니라 이 설계 때문일 수 있다.

## 그림으로 보기
```mermaid
flowchart TD
  F["포크에서 온 PR"] --> S["시크릿 미제공"]
  S --> N["API 키 필요한 AI 리뷰 실행 불가"]
  B["같은 저장소 브랜치 PR"] --> K["시크릿 제공"] --> R["AI 리뷰 실행"]
```
```mermaid
flowchart LR
  P["pull_request_target로 우회"] --> D["시크릿+쓰기 권한 실행"]
  D --> X["남의 코드·글을 다룸<br/>→ 위험"]
```

## 예시
- 오픈소스 저장소: 외부 기여자의 PR은 CI 테스트만 돌고 AI 리뷰는 안 달린다. 관리자가 필요한 PR만 브랜치로 가져와 리뷰를 돌린다.
- 교육 활용: "신뢰할 수 없는 입력과 비밀을 같은 곳에 두지 않는다"는 원칙을 사례로 토론한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| `pull_request`(포크) | 시크릿 없음, 쓰기 토큰 없음 |
| `pull_request_target` | 기본 브랜치 문맥에서 읽기·쓰기 권한을 받음. 포크 코드 취급 시 위험 |
| [claude-code-action](#claude-code-action) | 이 제한을 받는 AI 리뷰 액션 |
| [pull_request_target 위험](#pull-request-target-risk) | 같은 위험을 자세히 보는 노드 |

## 더 읽을거리
- [Claude Code GitHub Actions — Run a skill](https://code.claude.com/docs/en/github-actions) — 포크 PR에서 리뷰가 돌지 않는 이유(직접 읽음).
- [Workflow syntax — permissions](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#permissions) — 포크와 pull_request_target의 토큰 권한(직접 읽음).
