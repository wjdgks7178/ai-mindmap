# 순위 기반 vs 점수 기반 융합

> 여러 검색 결과를 합칠 때 **순위만** 쓰는 방식(RRF)과 **점수를 정규화해** 쓰는 방식(상대 점수 융합)이 있다. 순위 방식은 척도 차이에 강하고 단순하지만 점수의 *격차* 정보를 버리고, 점수 방식은 격차를 살리지만 정규화와 가중치 조정이 필요하다.

## 쉽게 말하면
달리기 대회에서 두 종목 결과를 합친다. "등수"만 쓰면 1등과 2등이 0.01초 차이든 10초 차이든 같게 취급된다. "기록"을 쓰면 격차가 살지만 종목마다 단위(초, 미터)가 다르니 먼저 같은 눈금으로 맞춰야 한다.

## 자세히
- **순위 기반(RRF)**: 점수 대신 순위로 1/(k+순위)를 합산(Cormack 외 2009). 서로 다른 시스템의 점수 척도를 몰라도 되고 메모리·구현이 단순하다([RRF의 기원](#cormack-rrf-origin)).
- **점수 기반(상대 점수 융합, Weaviate 블로그 직접 읽음)**: 각 검색의 점수를 **최소-최대 정규화**(최고 1, 최저 0)한 뒤 `alpha` 가중합. Weaviate는 rankedFusion(RRF)을 v1.24 전까지 기본으로 쓰다 relativeScoreFusion(v1.20 추가, v1.24부터 기본)으로 바꿨다.
- **순위 방식의 단점(같은 글)**: 순서만 남기고 점수 격차를 버린다. 예: 벡터 점수 상위 4개가 0.600, 0.598, 0.596, 0.594로 거의 같은데도 순위 점수는 위치에 따라 벌어진다. 키워드 1위(5.0)가 2위(2.6)를 압도하는 큰 격차도 무시된다.
- **정규화 예(키워드 점수)**: 5.0→1.0, 2.6→0.511, 2.3→0.450, 0.2→0.022, 0.09→0.0. alpha=0.5 합산 결과 ID1 0.993, ID0 0.752, ID2 0.725 등. 같은 예에서 순위 융합은 ID2를 1위로 본다고 서술하나 글의 요약 표는 자체 모순이 있어 수치를 신뢰하지 말라고 필자가 판단(원문 표 불일치).
- **평가 주장**: 저자들 내부 벤치마크(FIQA)에서 상대 점수 융합이 순위 융합보다 recall이 약 6% 개선됐다고 주장(독립 검증 아님).
- **점수 방식의 약점(일반론)**: 최대·최소가 이상치에 민감, 검색 결과 집합마다 정규화 범위가 달라 비교가 불안정, alpha 튜닝 필요. 순위 방식은 튜닝이 거의 필요 없다.
- **선택 지침**: 점수 분포가 안정적이고 평가 세트가 있으면 점수 융합을 시험하고, 빠르게 안정적인 기준선이 필요하면 RRF.

## 그림으로 보기
```mermaid
flowchart LR
  A["벡터 점수<br/>0.600 0.598 0.596"] --> R["순위로 변환<br/>1,2,3 (격차 소실)"]
  A --> N["min-max 정규화<br/>격차 유지"]
  R --> RRF["RRF 합산"]
  N --> W["alpha 가중합"]
```
```mermaid
flowchart TD
  Q{"점수 분포를 믿을 수 있나?"} -->|"예, 평가 세트 있음"| S["점수 융합 + alpha 튜닝"]
  Q -->|"아니오·빠른 기준선"| R["RRF (k=60)"]
```

## 예시
```python
def minmax(s):
    lo, hi = min(s.values()), max(s.values())
    return {d: (v-lo)/(hi-lo) if hi>lo else 0 for d, v in s.items()}
def score_fusion(vec, bm25, alpha=0.5):
    v, b = minmax(vec), minmax(bm25)
    ids = set(v) | set(b)
    return sorted(ids, key=lambda d: -(alpha*v.get(d,0)+(1-alpha)*b.get(d,0)))
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| RRF | 순위만, 척도 불변, 튜닝 거의 없음 |
| 상대 점수 융합 | 정규화 점수 가중합, alpha 필요 |
| CombSUM류 | 정규화 없이 점수 합(척도 문제) |
| [순위 상수 k](#rank-constant-k) | RRF의 유일한 주요 매개변수 |

## 더 읽을거리
- [Weaviate: Hybrid search fusion algorithms](https://weaviate.io/blog/hybrid-search-fusion-algorithms) — rankedFusion vs relativeScoreFusion(직접 읽음; 벤더 자체 평가).
- [Cormack 외 (SIGIR 2009)](https://cormack.uwaterloo.ca/cormacksigir09-rrf.pdf) — RRF 원논문(직접 읽음).
