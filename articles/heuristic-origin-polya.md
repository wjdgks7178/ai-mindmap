# 폴리아 휴리스틱

> 수학자 George Pólya가 『How to Solve It』에서 정리한 문제 해결의 경험칙(휴리스틱). AI의 휴리스틱 탐색이라는 말의 뿌리.

## 쉽게 말하면
막힌 문제를 마주했을 때 "비슷한 문제를 푼 적 있나? 더 쉬운 특수한 경우부터 풀어 볼까? 그림을 그려 볼까?" 같은 요령 모음이다. 정답을 보장하지 않지만 시작할 길을 준다.

## 자세히
- **책**: 『How to Solve It』은 수학과 비수학 문제를 푸는 일반적 휴리스틱과 교사용 조언, 휴리스틱 용어의 소사전을 담고 있다. 여러 언어로 번역되어 100만 부 넘게 팔렸고 지금도 수학 교육에서 쓰인다(Wikipedia).
- **AI와의 연결**: [Logic Theorist](#logic-theorist)의 연구자들이 "휴리스틱"이라는 용어를 Pólya에게서 빌려 탐색 가지치기에 썼다. Douglas Lenat의 Automated Mathematician과 Eurisko도 Pólya에게서 영감을 받았다.
- **의미**: AI에서 휴리스틱은 정확성을 일부 포기하고 속도를 얻는 경험칙([휴리스틱 탐색](#heuristic-search)). 사람의 문제 풀이 요령이 기계의 탐색 요령으로 번역됐다.
- 한계: 이 문서가 다루지 않은 세부(출판 연도·4단계 틀)는 이 글에서 단정하지 않았다. 필요하면 책 원문 확인.
- 교육 활용: [소크라테스 문답법](#socratic-method)이나 [파인만 기법](#feynman-technique)처럼 "스스로 묻는 도구"로 가르치기 좋다(해석).

## 그림으로 보기
```mermaid
flowchart LR
    P["Pólya 『How to Solve It』"] --> H["휴리스틱 개념"] --> L["Logic Theorist의 탐색 가지치기"] --> M["현대 휴리스틱 탐색"]
```

```mermaid
flowchart TB
    Q["막힌 문제"] --> A["비슷한 문제?"]
    Q --> B["더 쉬운 경우?"]
    Q --> C["그림으로 그리기"]
```

## 예시
- 수업: 어려운 서술형 문제를 "숫자를 작게 바꿔 풀어 보기" 휴리스틱으로 접근.
- AI 교육: 같은 요령을 프롬프트에 적용("먼저 쉬운 경우로 풀어 보고 일반화해 줘").

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 휴리스틱 | 경험칙, 정답 보장 없음 |
| 알고리즘 | 정해진 절차로 정답 보장 |
| [휴리스틱 탐색](#heuristic-search) | AI에서 경험칙을 탐색 순서에 적용 |

## 더 읽을거리
- [George Pólya (Wikipedia)](https://en.wikipedia.org/wiki/George_P%C3%B3lya) — 책의 성격과 영향.
- [Logic Theorist (Wikipedia)](https://en.wikipedia.org/wiki/Logic_Theorist) — 휴리스틱 용어 차용.
