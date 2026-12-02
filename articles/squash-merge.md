# Squash and merge

> GitHub에서 PR의 모든 커밋을 하나의 커밋으로 합쳐 기본 브랜치에 넣는 병합 방식. 작은 수정·되돌림 커밋이 이력에 남지 않아 main이 "PR 하나 = 커밋 하나"로 깔끔해진다.

## 쉽게 말하면
책 한 장을 쓰면서 남긴 초고 10장을 모두 보관하지 않고, 완성본 한 장만 서가에 꽂는 것과 같다. 서가(main)는 간결해지지만 초고(중간 과정)는 서가에서 사라진다.

## 자세히
(GitHub 공식 문서 "About pull request merges" 직접 확인 2026-12.)
- **동작**: PR의 모든 커밋을 단일 커밋으로 합쳐 기본 브랜치에 fast-forward 방식으로 넣는다. 쓰려면 저장소에 쓰기 권한이 있어야 하고 저장소가 squash 병합을 허용해야 한다.
- **커밋 메시지**: GitHub가 기본 메시지를 만들며 수정할 수 있다. 저장소 설정과 커밋 수에 따라 PR 제목·설명·커밋 정보에서 가져온다. 관리자가 기본값을 설정할 수 있다. 작성자 지정과 공동 저자 처리는 이 문서에 없어 이번엔 확인하지 못했다.
- **언제 쓰나(문서)**: PR이 하나의 논리적 변경이고 잔 수정(fixup) 커밋이 많을 때, 수명이 짧은 브랜치일 때.
- **주의(문서)**:
  - 중간 커밋은 기본 브랜치에 개별로 남지 않는다.
  - 같은 head 브랜치를 squash 후에도 계속 쓰면 다음 PR에 이미 squash된 커밋이 다시 섞여 반복 충돌이 날 수 있다("squash는 수명 짧은 브랜치에 가장 잘 맞는다"). 오래 쓰는 브랜치는 병합 커밋이나 다음 PR 전에 rebase를 고려한다.
- **세 방식 비교(문서)**:
  | 방식 | 결과 이력 | 개별 커밋 | 병합 커밋 |
  |---|---|---|---|
  | Merge commit | 완전한 이력, 병합 지점 명시 | 그대로 보존 | 있음 |
  | Squash and merge | 간결, PR당 한 커밋 | 하나로 합침 | 없음(fast-forward) |
  | Rebase and merge | 일직선 | 보존하되 새 SHA로 다시 씀 | 없음 |
  전체 이력이 중요하면 병합 커밋, 한 논리 변경의 깔끔한 기록이면 squash, 잘 정돈된 커밋의 일직선 이력이면 rebase.
- **AI 작업과 어울림(이 지도의 해석)**: 에이전트가 "WIP", "fix", "oops" 같은 커밋을 많이 남기는 경우 squash가 이력을 정리해 준다. 반대로 단계별 커밋으로 문제 지점을 찾고 싶다면 병합 커밋을 선택한다. PR 제목·설명을 사람이 읽을 수 있게 다듬어야 최종 커밋 메시지가 좋아진다.

## 그림으로 보기
```mermaid
flowchart LR
  A["PR: 커밋 5개"] -->|"Squash and merge"| B["main에 커밋 1개"]
```
```mermaid
flowchart TD
  M["Merge commit: 이력 전부 + 병합점"] --- S["Squash: 한 커밋"]
  S --- R["Rebase: 일직선, 새 SHA"]
```

## 예시
에이전트가 `ai/restyle` 브랜치에서 "wip", "fix css", "revert", "final" 등 커밋 8개를 만들었다. PR을 squash로 병합하고 메시지를 "사이트 스타일 정리: 헤더·버튼 통일"로 다듬자 main에는 의미 있는 한 커밋만 남았다(가상 사례).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| Squash and merge | 여러 커밋을 하나로 |
| [fast-forward 병합](#fast-forward-merge) | 커밋을 그대로 앞으로 이동 |
| Rebase and merge | 커밋을 보존하되 다시 씀 |
| Merge commit | 병합 지점을 남기는 방식 |

## 더 읽을거리
- [About pull request merges (GitHub Docs)](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/incorporating-changes-from-a-pull-request/about-pull-request-merges) — 세 병합 방식과 squash 주의점(직접 확인, 1차 출처).
