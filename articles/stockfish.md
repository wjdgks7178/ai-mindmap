# Stockfish

> 누구나 쓸 수 있는 오픈소스(GPL-3.0 이상) 체스 엔진. 알파-베타 탐색을 중심으로 하고 2020년부터 신경망 평가(NNUE)를 더해, CPU에서 도는 가장 강한 엔진으로 평가된다.

## 쉽게 말하면
수많은 수를 앞서 내다보며 "이 수는 얼마나 좋은가"를 점수로 매겨 가장 좋은 수를 고르는 계산기다. 오랫동안 점수 매기는 규칙을 사람이 설계했고, 지금은 그 점수 매기기를 작은 신경망이 맡는다. 자기대국으로 배우는 AlphaZero와 비교되는 "전통 엔진"의 대표다.

## 자세히
- **기원**: Tord Romstad가 2004년 Glaurung을 공개했고, Marco Costalba가 2008년 이를 포크해 그해 11월 Stockfish 1.0을 냈다. Romstad는 더 강해진 Stockfish를 위해 Glaurung 개발을 접었다. 지금은 커뮤니티가 관리한다(Wikipedia).
- **탐색과 평가**: 손으로 설계한 여러 휴리스틱을 가진 알파-베타 탐색(PVS)과 비트보드로 국면을 표현한다. 2020-09-02 Stockfish 12에서 NNUE(효율적으로 갱신되는 신경망)가 도입됐다. 개념은 장기(쇼기)에서 왔다. 공식 블로그는 Stockfish 11보다 이긴 쌍이 진 쌍의 최소 10배라고 한다. NNUE는 CPU에서 매우 효율적으로 계산돼 엔진은 CPU 전용으로 남는다. 2023-07에는 고전 평가 함수가 제거돼 완전 신경망 평가가 됐다.
- **Fishtest**: 2013년부터 자원봉사자가 CPU 시간을 기부하는 분산 테스트 틀. 변경안을 기준 버전과 순차 확률비 검정으로 시험한다. 첫 12개월에 120 Elo를 얻었고, 2026-11 기준 20,900 CPU-년과 103억 판이 쌓였다고 한다.
- **대회**: TCEC에서 19회 우승, 시즌 18 이후 모든 슈퍼파이널에서 우승했다. Leela에 시즌 15·17에서 졌다. CCRL 기준 2026-11 추정 Elo 약 3650.
- **AlphaZero와의 대결(2017-12)**: Stockfish 8과 100판에서 AlphaZero가 25승(백)·3승(흑)·72무, 패 없음. 이 대결의 조건 논란은 [AlphaZero 비교 조건 비판](#alphazero-fairness-critique) 참고. 이를 본떠 오픈소스 Leela Chess Zero가 만들어졌고 2019-01에 Stockfish 8을 이겼다.
- **한계**: 규칙을 안 가르치고 배우는 범용성은 없다. 체스 전용이다.

## 그림으로 보기
```mermaid
flowchart LR
    P["현재 국면"] --> S["알파-베타 탐색: 수 읽기"] --> E["NNUE 평가: 점수"] --> B["최선의 수"]
```

```mermaid
flowchart LR
    G["Glaurung 2004"] --> S1["Stockfish 1.0 2008"] --> F["Fishtest 2013"] --> N["NNUE 2020"] --> A["완전 신경망 평가 2023"]
```

## 예시
- Lichess·Chess.com의 분석 기능과 많은 체스 프로그램이 Stockfish를 UCI로 불러 쓴다.
- 교육: 같은 국면에서 사람의 직관과 엔진의 점수를 비교해 "탐색 대 학습"을 설명한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| Stockfish | 탐색 중심 + NNUE 평가, CPU |
| [AlphaZero](#alphazero) | 자기대국 강화학습 + MCTS, 비공개 |
| [NNUE](#nnue) | Stockfish가 쓰는 신경망 평가 방식 |
| [미니맥스](#minimax) | 알파-베타의 기반이 되는 탐색 원리 |
| [몬테카를로 트리 탐색](#monte-carlo-tree-search) | Leela·AlphaZero 계열의 탐색 |

## 더 읽을거리
- [Stockfish (chess) (Wikipedia)](https://en.wikipedia.org/wiki/Stockfish_(chess)) — 역사·Fishtest·TCEC(마지막 일부는 못 읽음).
- [Stockfish 12 공식 블로그](https://stockfishchess.org/blog/2020/stockfish-12/) — NNUE 도입 설명.
