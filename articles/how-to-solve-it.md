# How to Solve It

> 수학자 George Pólya가 1945년에 낸 문제 해결 안내서. "문제를 이해하고, 계획을 세우고, 실행하고, 되돌아본다"는 4단계와 67개 항목의 요령(휴리스틱) 사전으로 유명하며 초기 AI 연구자들에게 영향을 줬다.

## 쉽게 말하면
막힌 문제를 만났을 때 펼쳐 보는 "문제 풀이 체크리스트"다. 정답을 알려 주는 책이 아니라 "비슷한 쉬운 문제를 먼저 풀어 봤나? 그림을 그려 봤나? 거꾸로 생각해 봤나?" 같은 질문을 던지는 책이다.

## 자세히
(위키피디아 How to Solve It 기준)
- **출간**: 1945년 Princeton University Press.
- **4단계**: ① 문제 이해 ② 계획 수립 ③ 계획 실행 ④ 되돌아보기. 단계는 서로 겹치며 풀이자는 관점을 계속 바꿔야 한다고 강조한다.
- **휴리스틱 사전**: 가장 큰 부분으로 어려운 문제를 위한 제안 67개 항목. 예: 유추(analogy), 보조 문제(auxiliary problem), 그림 그리기, 일반화, 특수화, 거꾸로 풀기(working backwards).
- **영향**: AI 선구자 Allen Newell과 Marvin Minsky가 Pólya의 휴리스틱 연구를 칭찬했다. Minsky는 "모든 사람이 문제 풀이에 관한 Pólya의 작업을 알아야 한다"고 썼다. 소련 공학자 Genrich Altshuller의 TRIZ 방법이 Pólya의 생각과 평행하고, 프로그래머의 디버깅 안내서로도 사랑받았다. (Herbert Simon·Douglas Lenat와의 직접 연결은 읽은 문서에 없다. Lenat는 [Eurisko와 Automated Mathematician](#eurisko-automated-mathematician) 참고.)
- **AI와의 연결**(해석): "휴리스틱(경험적 요령)"은 AI 탐색에서 [허용 가능한 휴리스틱](#admissible-heuristic)이나 [수단-목적 분석](#means-ends-analysis)의 하위 목표 생성처럼 탐색을 안내하는 규칙으로 이어졌다. 오늘날 LLM에 "문제를 단계로 나눠라"라고 지시하는 것도 같은 계보로 볼 수 있다([프롬프트에 쓰는 문제 해결 요령](#prompt-heuristics)).
- **교육 활용**(해석): 사람과 AI 모두에게 적용 가능한 "막혔을 때 질문 목록"으로 쓸 수 있다.

## 그림으로 보기
```mermaid
flowchart LR
    U["1 문제 이해"] --> P["2 계획 수립"] --> E["3 계획 실행"] --> L["4 되돌아보기"]
    L -.->|"관점 전환"| U
```

```mermaid
flowchart TD
    H["막힘"] --> A["유추: 비슷한 풀린 문제는?"]
    H --> B["특수화: 쉬운 경우부터"]
    H --> C["거꾸로: 목표에서 출발"]
    H --> D["그림 그리기"]
```

## 예시
- 사업 분석 문제: "시장 규모를 모르겠다" → 특수화(한 도시의 규모부터), 유추(비슷한 업종의 비율), 거꾸로(목표 매출에 필요한 고객 수). 교육에서는 수강생이 업무 문제에 이 질문 5개를 적용한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 휴리스틱 | 보장 없는 경험적 요령 |
| 알고리즘 | 정해진 절차로 해를 보장 |
| How to Solve It | 사람의 문제 해결 요령서 |
| [수단-목적 분석](#means-ends-analysis) | AI로 옮긴 하위 목표 전략 |

## 더 읽을거리
- [How to Solve It (Wikipedia)](https://en.wikipedia.org/wiki/How_to_Solve_It) — 4단계, 휴리스틱 사전, 영향.
