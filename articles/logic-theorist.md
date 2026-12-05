# Logic Theorist

> 1956년 Allen Newell, Herbert Simon, Cliff Shaw가 완성한, 수학 정리를 스스로 증명한 프로그램. "최초의 AI 프로그램"으로 자주 불린다.

## 쉽게 말하면
수학 문제집의 증명 문제를 컴퓨터가 풀어 보인 첫 사례다. 모든 길을 다 가 보는 대신 "유망해 보이는 길"만 따라가는 요령을 넣은 것이 포인트다.

## 자세히
- **성과**: 『Principia Mathematica』 2장의 처음 52개 정리 중 38개를 증명했다. 정리 2.85에서는 더 짧은 증명을 찾았고 Russell이 반겼다고 전해진다. 한 저널은 저자 중 하나가 프로그램이라는 점을 놓친 채 논문을 거절했다.
- **방식**: 추론을 가설에서 목표로 가는 탐색 트리로 모델링. 트리가 지수적으로 커지므로 George Pólya에서 빌린 "휴리스틱"으로 가능성 낮은 가지를 쳐 냈다. 이는 [조합 폭발](#combinatorial-explosion)에 대한 초기 대응이다.
- **다트머스에서의 반응**: 1956 [다트머스 회의](#dartmouth-1956)에서 발표됐으나 반응은 미지근했고 참석자 다수가 장기적 의의를 알아보지 못했다.
- **의의**: 기호주의 AI의 출발점이며 "추론 = 기호 탐색" 관점을 대표한다. 이후 [전문가 시스템](#expert-systems)으로 이어졌다.

## 그림으로 보기
```mermaid
flowchart LR
    H["공리·가설"] --> T["탐색 트리"]
    T -->|휴리스틱으로 가지치기| G["목표 정리"]
```

```mermaid
flowchart LR
    L["Logic Theorist 1956"] --> E["전문가 시스템"] --> W["AI 겨울"]
```

## 예시
- 교육: 퍼즐(미로 찾기)로 "전부 시도"와 "휴리스틱 사용"의 시도 횟수를 비교한다.
- 비교: 요즘 LLM의 추론 모델이 검증기와 함께 탐색하는 방식과 대비해 본다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| Logic Theorist | 정리 증명 프로그램(기호 탐색) |
| [튜링 테스트](#turing-test) | 대화로 재는 아이디어 |
| [기호주의 대 연결주의](#symbolic-vs-connectionist) | Logic Theorist는 기호주의 쪽 |

## 더 읽을거리
- [Logic Theorist (Wikipedia)](https://en.wikipedia.org/wiki/Logic_Theorist) — 성과·휴리스틱·다트머스 반응.
