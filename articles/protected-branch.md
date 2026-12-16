# 보호 브랜치 (protected branch)

> `main` 같은 중요한 브랜치에 **직접 푸시·강제 푸시·삭제를 막고 리뷰·검사 통과를 요구**하는 저장소 규칙. AI 에이전트가 실수로 망가뜨리는 것을 막는 안전망이다.

## 쉽게 말하면
회사 금고(main)에는 직원이 혼자 열지 못하고, 두 사람 승인과 점검표(CI)를 통과해야 넣을 수 있게 하는 규정이다. 에이전트가 실수로 열쇠를 잘못 돌려도 금고는 안전하다.

## 자세히
(GitHub Docs "About protected branches", 2026-12-16 확인.)
- 강제 가능한 규칙: ① PR 리뷰(승인 수, 코드 오너 승인, 새 커밋 시 기존 승인 무효화, 마지막 푸시한 사람 외의 승인), ② 상태 검사 통과(브랜치가 최신이어야 하는지 strict/loose), ③ 서명된 커밋만 허용, ④ 선형 이력(머지 커밋 금지, squash 또는 rebase만), ⑤ **강제 푸시·삭제 차단**.
- 기본 동작: 보호 규칙은 강제 푸시와 브랜치 삭제를 **기본으로 막으며**, 끌 수도 있다. 관리자나 "bypass" 권한 역할은 기본적으로 예외인데, 이들에게도 규칙을 적용하는 설정이 있다.
- AI 에이전트와의 관계: 에이전트의 Bash 규칙으로 `git push --force`를 막는 것은 우회될 수 있지만([Bash 규칙의 한계](#bash-rule-limits)), 서버 쪽 보호 브랜치는 클라이언트 설정과 무관하게 막아 준다(일반 설명). 에이전트에게 쓰는 토큰의 권한도 최소화한다.
- 권고(제안): `main` 보호 + 필수 CI + 에이전트는 별도 작업 브랜치에서 PR로만 반영.

## 그림으로 보기
```mermaid
flowchart LR
  A["에이전트 작업 브랜치"] --> PR["Pull Request"]
  PR --> R["리뷰 승인"]
  PR --> C["상태 검사 통과"]
  R --> M["main 병합"]
  C --> M
  A -.직접 push/force push.-> X["차단"]
```

## 예시
- 저장소 설정 → Branches → 규칙 추가: "Require a pull request", "Require status checks", "Block force pushes".

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 보호 브랜치(서버) | 서버가 강제 |
| 로컬 훅·에이전트 규칙 | 클라이언트 측, 우회 가능 |
| 코드 오너 | 파일별 필수 승인자 지정 |

## 더 읽을거리
- [About protected branches (GitHub Docs)](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches) — 규칙 종류와 기본 동작.
