# Nit 코멘트

> 필수가 아닌 사소한 지적에는 **"Nit:" 접두어**를 붙여 작성자가 무시해도 됨을 알린다.

## 쉽게 말하면
교정지에서 "꼭 고칠 것"과 "취향 차이지만 참고"를 구분해 표시하는 것이다.

## 자세히
(Google Engineering Practices 직접 확인.)
- 리뷰어는 사소한 점도 말할 수 있지만 비필수 코멘트에는 **"Nit:"** 를 붙여 작성자가 **무시할 수 있다**는 걸 알려야 한다.
- 가르치는 코멘트가 표준상 필수가 아니면 nit로 표시해 선택 사항임을 분명히 한다.
- 심각도 표시 일반: "Nit:"(사소), "Optional"/"Consider"(제안), "FYI"(미래 참고).
- 스타일 가이드에 없는 개인 취향은 nit로 하고 제출을 막지 않는다.

## 그림으로 보기
```mermaid
flowchart LR
  C["코멘트"] --> S{"필수?"}
  S -->|예| R["수정 필요"]
  S -->|아니오| N["Nit: 접두어, 선택"]
```

## 예시
`Nit: 변수명을 userId로 하면 더 명확할 수 있어요.`

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| Nit | 무시 가능한 사소한 의견 |
| 필수 코멘트 | 반영 필요 |

## 더 읽을거리
- [Google Engineering Practices: The Standard of Code Review](https://google.github.io/eng-practices/review/reviewer/standard.html) — 직접 읽음.
- [Google Engineering Practices: How to write code review comments](https://google.github.io/eng-practices/review/reviewer/comments.html) — 직접 읽음.
