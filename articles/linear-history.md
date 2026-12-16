# 일직선 이력 (linear history)

> 브랜치 합류 지점(머지 커밋) 없이 **커밋이 한 줄로 이어진 이력**. GitHub의 "Require linear history" 보호 규칙은 머지 커밋을 막아 squash 또는 rebase 병합만 허용한다.

## 쉽게 말하면
기차 객차가 한 줄로 이어진 모습이다. 갈라졌다 합쳐지는 선로(머지 커밋)가 없으니 "무슨 일이 어떤 순서로 있었나"를 위에서 아래로 읽기 쉽다.

## 자세히
(GitHub Docs "About protected branches", 2026-12-16 확인.)
- 보호 브랜치 규칙의 하나: **선형 이력**을 요구하면 **머지 커밋이 금지**되어 병합은 **squash** 또는 **rebase**만 가능하다.
- 같은 규칙 묶음: PR 리뷰 필수, 상태 검사 통과, 서명된 커밋, 강제 푸시·삭제 차단 등([보호 브랜치](#protected-branch)).
- 장점(일반 설명): `git log`가 단순해지고 `git bisect`로 문제 커밋을 찾기 쉬우며 되돌리기(revert)도 간단하다. 단점: 분기·합류 같은 작업 맥락이 이력에서 사라진다.
- squash merge 시 커밋 메시지는 [PR 제목 규칙](#pr-title-as-commit-message)에 좌우된다.
- AI 에이전트 협업: 에이전트가 작은 커밋을 많이 쌓아도 squash로 PR당 한 커밋으로 정리하면 main 이력이 깔끔해진다(제안).

## 그림으로 보기
```mermaid
flowchart LR
  A["커밋 A"] --> B["커밋 B"] --> C["커밋 C"] --> D["커밋 D"]
  X["머지 커밋<br/>두 갈래 합류"] -.선형 이력 규칙에서 금지.-> D
```

## 예시
- 저장소 설정 → 브랜치 보호 → "Require linear history" 체크. 이후 PR의 병합 버튼에서 "Create a merge commit"이 비활성화된다(일반 UI 설명).

## 헷갈리는 것과 비교
| 병합 방식 | 선형 이력 규칙 |
|---|---|
| merge commit | 금지 |
| squash | 허용 |
| rebase and merge | 허용 |

## 더 읽을거리
- [About protected branches (GitHub Docs)](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches) — 선형 이력 규칙.
