# nDCG·Recall 검색 평가

> **Recall@k**는 "정답이 상위 k개 안에 들어왔는가", **nDCG@k**는 "정답이 얼마나 위쪽에 놓였는가(등급까지 고려)"를 재는 검색 품질 지표다.

## 쉽게 말하면
시험 답안 10장 중 정답 카드를 찾는 게임이다. Recall은 "정답 카드가 10장 안에 있나?"만 본다. nDCG는 "정답이 1번째에 있으면 만점, 10번째면 감점"처럼 **순서까지** 채점한다.

## 자세히
(Wikipedia "Discounted cumulative gain" 직접 읽음, 2026-12-12. Recall 정의는 일반 지식.)
- **DCG**: `DCG_p = Σ rel_i / log2(i+1)` — 위치 i가 뒤로 갈수록 가치가 로그로 깎인다. 대안식 `(2^rel − 1)/log2(i+1)`은 높은 등급을 더 강조하며, 이진 관련도에서는 두 식이 같다.
- **nDCG**: `DCG / IDCG`. IDCG는 이상적 순서의 DCG이며, 0~1로 정규화된다.
- **예(문서의 계산)**: 관련도 3,2,3 → DCG₃ ≈ 5.762, 이상 순서 3,3,2의 IDCG₃ ≈ 5.893, nDCG₃ ≈ 0.978.
- **주의(문서)**: nDCG는 빠진 문서를 자동으로 벌하지 않는다. 결과 개수를 고정(nDCG@5)하고 빈 칸에 최저점을 줘야 한다.
- **Recall@k(일반)**: 관련 문서 중 상위 k에 들어온 비율. RAG의 1단계 검색은 recall이, 사용자에게 보이는 순위는 nDCG가 중요하다. [BEIR](#beir)는 nDCG@10을 주로 쓴다.

## 그림으로 보기
```mermaid
flowchart LR
  R["검색 결과 순위"] --> RC["Recall@k: 상위 k에 정답 포함?"]
  R --> ND["nDCG@k: 위치·등급 반영"]
  RC --> U1["후보 확보 점검"]
  ND --> U2["순서 품질 점검"]
```
```mermaid
flowchart TD
  A["DCG 계산"] --> C["÷ IDCG"]
  B["이상적 순서 DCG"] --> C
  C --> D["nDCG 0~1"]
```

## 예시
- 정답 문서가 3위에 있으면 Recall@5=1이지만 nDCG는 1위일 때보다 낮다.
- [BM25 격자 탐색](#bm25-grid-search)의 목적 함수로 nDCG@10을 쓴다.

## 헷갈리는 것과 비교
| 지표 | 보는 것 |
|---|---|
| Recall@k | 정답 포함 여부(순서 무시) |
| Precision@k | 상위 k 중 정답 비율 |
| MRR | 첫 정답의 순위 역수 |
| nDCG@k | 순위+등급 가중 |

## 더 읽을거리
- [Discounted cumulative gain — Wikipedia](https://en.wikipedia.org/wiki/Discounted_cumulative_gain) — 공식·예제, 직접 읽음.
