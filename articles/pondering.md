# Pondering

> 상대가 생각하는 동안 놀지 않고, 상대가 둘 만한 수를 미리 가정해 생각해 두는 기능("permanent brain"이라고도 함).

## 쉽게 말하면
체스에서 내가 수를 두고 상대가 고민하는 동안, "상대가 아마 이 수를 둘 것"이라 예상하고 그다음 내 수를 미리 연구해 두는 것입니다. 예상이 맞으면 내 차례에 바로 대답하고, 틀리면 헛수고가 됩니다.

## 자세히
(Chessprogramming wiki "Pondering")
- **정의**: 상대의 수 두는 시간을 활용해 상대의 유력한 수를 고려하는 기법.
- **접근법**: 상대가 둘 수 있는 모든 수를 탐색하거나, 주요 변화(PV)에서 예상되는 상대 수를 가정하고 탐색하거나, 클러스터 구조에 맞춘 하이브리드.
- **ponder hit/miss**: 예상한 수가 나오면(hit) 남은 시간으로 탐색을 이어가거나 상황에 따라 즉시 두고, 빗나가면(miss) 예상 수를 되돌리고 탐색을 다시 시작합니다. Robert Hyatt에 따르면 적중률은 약 50%라고 합니다.
- **전치표의 역할**: 반복 심화와 함께 위치·점수·추천 수를 [전치표](#transposition-table)에 저장해 두면 내 차례에 바로 쓰거나 수 순서(move ordering)를 개선할 수 있습니다.
- **장단점**: 적중하면 빠르게 결정하고 탐색 효율이 높아지지만, 빗나가면 계산이 낭비되고 프로토콜 상태·시간 관리가 복잡해집니다([UCI 프로토콜](#uci-protocol), [시간 관리 휴리스틱](#time-management-heuristic)).
- **공정성 쟁점**: 한 PC에서 pondering과 엔드게임 테이블을 함께 쓸 때 자원 공유 문제, PC 대국에서 pondering이 공정한가 하는 논의가 포럼에 있습니다(제목만 확인). [TCEC](#tcec)는 pondering을 끈 조건으로 대회를 엽니다(위키백과).
- **일반화**: 사용자 입력을 기다리는 동안 응답 후보를 미리 계산해 두는 "추측 실행" 설계와 비슷한 발상입니다(해석).

## 그림으로 보기
```mermaid
flowchart TD
    A["내 수 착수"] --> B["상대 차례: 예상 수 가정 후 탐색"]
    B --> C{"상대가 예상 수를 둠?"}
    C -- "hit" --> D["쌓은 탐색 결과로 빠르게 응수"]
    C -- "miss" --> E["예상 수 되돌리고 재탐색"]
```

```mermaid
flowchart LR
    P["Pondering"] --> T["전치표에 결과 저장"] --> U["내 차례에 재사용"]
```

## 예시
- 엔진 설정의 Ponder=On: 상대 시간 동안 CPU를 쓰므로 같은 PC에서 두 엔진을 돌릴 때 자원 경쟁이 생김.
- 교육: 대기 시간 활용과 예측 실패 비용이라는 일반적 트레이드오프의 사례.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| Pondering | 상대 차례에 예상 수로 미리 탐색 |
| [시간 관리](#time-management-heuristic) | 내 차례 시간 배분 |
| [반복 심화](#iterative-deepening) | 깊이를 늘려 가는 탐색 방식 |
| 추측 디코딩 | LLM에서 미리 추측하고 검증하는 가속(개념적 유사) |

## 더 읽을거리
- [Pondering (Chessprogramming wiki)](https://www.chessprogramming.org/Pondering) — 개념·hit/miss·장단점.
- [Top Chess Engine Championship (Wikipedia)](https://en.wikipedia.org/wiki/Top_Chess_Engine_Championship) — TCEC의 pondering 꺼짐 조건.
