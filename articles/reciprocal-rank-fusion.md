# 상호 순위 융합(RRF)

> 여러 순위 목록을 합칠 때 각 문서의 점수를 **Σ 1/(k + 순위)**로 계산해 하나의 순위를 만드는 방법. 원점수가 아니라 순위만 쓰므로 서로 다른 척도의 검색 결과를 쉽게 합칠 수 있다.

## 쉽게 말하면
여러 심사위원이 낸 순위에서 위에 있을수록 큰 점수(1/순위)를 받고, 여러 명에게 높게 평가받은 후보가 합산에서 앞선다. 점수 체계가 서로 달라도 순위만 보므로 비교가 된다.

## 자세히
Elasticsearch 문서의 RRF 설명(열어 확인).
- **공식**: 문서의 점수 = 각 검색 결과 목록에서의 1/(k + rank)의 합(rank는 1부터). k(rank_constant)는 기본 60. 목록에 없는 문서는 그 목록에서 0.
- **성질**: 점수가 순위에만 의존하고 원래 관련도 점수에는 의존하지 않는다. 여러 목록에서 높은 순위인 문서가 높은 합산 점수를 받고, k가 크면 낮은 순위 문서의 영향이 커진다. 문서는 "튜닝이 필요 없다"고 설명하며 병합하는 신호들이 서로 관련 없어도 된다. 방법의 원출처는 Cormack 외(문서가 PDF로 링크, 본문에 저자명은 없음).
- **문서 예시(k=1)**: 문서 3이 BM25에서 2위, kNN에서 1위 → 1/(2+1)+1/(1+1)=0.8333, 문서 4가 BM25에서만 1위 → 1/(1+1)=0.5(파이썬으로 검산).
- **LLM 재순위화 비교**: PSC 논문에서 Kemeny–Young 집계가 RRF를 10번 비교 중 8번 앞섰고 평균 0.23점 높았다고 보고([PSC](#permutation-self-consistency)). RRF는 단순·빠른 대신 순위 간 쌍별 정보를 직접 쓰지 않는다(추론).
- 한계: k 선택이 결과에 영향을 준다.

## 그림으로 보기
```mermaid
flowchart LR
    R1["BM25 순위"] --> F["Σ 1/(k+순위)"]
    R2["kNN 순위"] --> F
    F --> O["융합 순위"]
```
```mermaid
flowchart TD
    A["높은 순위 + 여러 목록"] --> B["점수 큼"]
    C["낮은 순위 + 한 목록"] --> D["점수 작음"]
```

## 예시
```python
def rrf(rankings, k=60):
    s = {}
    for r in rankings:
        for pos, d in enumerate(r, 1):
            s[d] = s.get(d, 0) + 1 / (k + pos)
    return sorted(s, key=s.get, reverse=True)
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| RRF | 1/(k+순위) 합 |
| [보르다 계수](#borda-count) | 선형 위치 점수 합 |
| [Kemeny–Young](#kemeny-young-ranking) | 쌍별 일치·거리 최소 |

## 더 읽을거리
- [Elasticsearch — Reciprocal rank fusion](https://www.elastic.co/guide/en/elasticsearch/reference/current/rrf.html) — 공식·예시(열어 확인).
