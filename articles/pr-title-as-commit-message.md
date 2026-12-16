# PR 제목이 곧 커밋 메시지

> squash merge를 쓰는 팀에서는 **PR 제목이 main에 남는 커밋 제목**이 되도록 PR 제목을 커밋 메시지처럼 쓰는 관행. 단, 기본 동작은 PR 안 커밋 수에 따라 달라진다.

## 쉽게 말하면
여러 번 고친 원고를 한 쪽으로 합쳐 출판할 때, 출판본의 제목이 최종 기록으로 남는다. 그래서 PR을 낼 때 제목을 잘 지어야 나중에 역사를 읽기 쉽다.

## 자세히
(GitHub Docs "Configuring commit squashing for pull requests", 2026-12-16 확인.)
- 기본 동작: **PR에 커밋이 하나**면 squash 메시지는 그 **커밋의 제목과 메시지**를 쓴다. **둘 이상**이면 **PR 제목과 커밋 목록**을 쓴다. 즉 "PR 제목 = 커밋 제목"은 항상 성립하지 않는다.
- 저장소 설정(General → Allow squash merging 드롭다운)에서 기본 형식을 바꿀 수 있다: ① PR 제목만, ② PR 제목 + 커밋 상세, ③ PR 제목 + PR 설명.
- 실무 권고(제안): ① 팀 규칙을 "PR 제목만"으로 통일해 이력을 깔끔하게, ② 제목을 명령형·현재 시제로 간결히(예: "Add retry to payment client"), ③ 설명에는 이유·검증 방법을 적어 PR 페이지에 남긴다.
- AI 에이전트가 만드는 PR은 제목이 장황하거나 커밋마다 중복되기 쉬워 위 설정과 함께 가이드를 준다. 선형 이력 유지에는 [squash merge](#squash-merge)와 [선형 이력 규칙](#linear-history)이 이어진다.

## 그림으로 보기
```mermaid
flowchart TD
  P["PR"] --> C{"커밋 수"}
  C -->|"1개"| A["그 커밋의 제목·메시지"]
  C -->|"2개 이상"| B["PR 제목 + 커밋 목록"]
  A --> M["main의 squash 커밋"]
  B --> M
```

## 예시
- 설정을 "PR title only"로 하면 main 로그가 `Add retry to payment client (#123)` 한 줄씩 깔끔하게 쌓인다.

## 헷갈리는 것과 비교
| 병합 방식 | 커밋 메시지 |
|---|---|
| squash | PR 단위 한 커밋(위 규칙) |
| merge commit | 각 커밋 보존 + 머지 커밋 |
| rebase | 각 커밋 재적용 |

## 더 읽을거리
- [Configuring commit squashing (GitHub Docs)](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/configuring-pull-request-merges/configuring-commit-squashing-for-pull-requests) — 기본 메시지 규칙.
