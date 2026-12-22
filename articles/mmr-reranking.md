# MMR 재순위화

> 관련성이 높으면서 **이미 고른 항목과 덜 비슷한** 항목을 하나씩 뽑아 목록을 만드는 재순위화. 관련성과 다양성의 균형을 λ로 조절한다(Carbonell & Goldstein, 1998).

## 쉽게 말하면
뷔페에서 접시를 채울 때 맛있는 순으로만 담으면 전부 비슷한 고기 요리가 된다. "맛있고, 이미 담은 것과 다른 것"을 한 점씩 고르면 접시가 다양해진다.

## 자세히
(Re-ranking Based Diversification: A Unifying View, arXiv 1906.11285 기준)
- **목적함수**: F(S) = Σ_{i∈S} [ λ·sim1(u, i) − (1−λ)·max_{j∈S\{i}} sim2(i, j) ]. sim1은 사용자 u와 아이템 i의 **관련성**, sim2는 아이템 간 **유사도**. λ는 관련성-다양성 균형 하이퍼파라미터.
- **탐욕 선택(일반 알고리즘)**: S를 비우고, 후보마다 λ·관련성 − (1−λ)·(이미 고른 것과의 최대 유사도)를 계산해 최고점 항목을 추가, 목록이 K개가 될 때까지 반복. 첫 항목은 가장 관련성 높은 것.
- **λ 해석**: λ=1이면 순수 관련성 순위, λ=0이면 다양성 최대. **라이브러리마다 λ의 방향이 반대인 경우가 있어** 규약을 확인해야 한다(검색 요약).
- **성질**: 목적함수는 부분모듈러(submodular) 형태로 탐욕 알고리즘이 근사 보장을 갖는다(논문이 다양화 재순위 알고리즘을 부분모듈러 관점으로 정리).
- **용도**: 추천의 다양성 확보, RAG 검색 결과의 중복 제거, 요약.

## 그림으로 보기
```mermaid
flowchart LR
    C["후보 K'개"] --> M["MMR 점수 = λ·관련성 − (1−λ)·최대 유사도"] --> P["최고점 선택"] --> S["선택 집합에 추가"] --> M
```
```mermaid
flowchart TD
    L1["λ = 1: 관련성만"] --- L0["λ = 0: 다양성만"]
```

## 예시
```python
def mmr(rel, sim, k=10, lam=0.7):
    sel = []; cand = list(range(len(rel)))
    while len(sel) < k and cand:
        best = max(cand, key=lambda i: lam*rel[i] - (1-lam)*(max(sim[i][j] for j in sel) if sel else 0))
        sel.append(best); cand.remove(best)
    return sel
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| MMR | 관련성 vs 중복 억제 |
| [캘리브레이션 추천](#calibrated-recommendation) | 취향 비율에 맞춤 |
| 인기 억제 재순위 | 인기 아이템 감점 |

## 더 읽을거리
- [Re-ranking Based Diversification: A Unifying View (arXiv 1906.11285)](https://arxiv.org/pdf/1906.11285) — MMR 목적함수와 λ.
