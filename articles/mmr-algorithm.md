# MMR 알고리즘

> **Maximal Marginal Relevance**: 다음 항목을 고를 때 "질의(또는 사용자)와의 관련도"에서 "이미 고른 항목들과의 중복도"를 빼서 점수를 매기는 **탐욕적 재순위화** 방법. λ 하나로 관련도와 다양성의 비중을 조절한다.

## 쉽게 말하면
회식 메뉴를 하나씩 고른다. 첫 번째는 가장 인기 있는 메뉴(삼겹살). 두 번째는 두 번째로 인기 있는 메뉴(갈비)가 아니라, 이미 고른 고기와 겹치지 않는 메뉴(냉면)에 가산점을 준다. "인기 + 새로움"을 한 점수로 계산해 순서대로 채워 가는 방식이다.

## 자세히
(Carbonell & Goldstein, SIGIR 1998 "The Use of MMR, Diversity-Based Reranking…" — 발표 슬라이드와 여러 2차 설명으로 확인. 원논문 본문·정식 수식은 직접 열람하지 못함)
- **식(2차 자료 표기)**: 다음에 고를 항목 = argmax_{d ∈ 후보} [ λ · Sim₁(d, q) − (1−λ) · max_{d′ ∈ 선택된 집합} Sim₂(d, d′) ]. q는 질의(추천에서는 사용자·문맥), Sim₂는 항목 간 유사도(보통 코사인).
- **탐욕적**: 한 번에 하나씩 고르고 선택 집합을 갱신하는 과정을 k개가 찰 때까지 반복.
- **λ**: 1이면 관련도 순 정렬과 같고, 0이면 최대 다양성 순위. 높은 λ는 정확도, 낮은 λ는 다양성(슬라이드 요약). 사용자가 조절할 수 있는 다양성이라는 점이 설계 동기였다.
- **원 논문의 평가(슬라이드 기준)**: 문서 재정렬 실험에서 학부생 5명 중 4명이 관련도 단독 검색보다 MMR을 선호했다는 소규모 사용자 평가. 요약에서는 1998년 5월 SUMMAC 평가에서 질의 관련 요약의 F점수 0.73으로 최고 유용도를 얻었고 긴 문서에서 더 잘 작동했다고 소개한다(슬라이드 요약, 규모 작음).
- **직접 돌려 본 장난감**(항목 12개: 주제 0이 8개·주제 1이 4개, 같은 주제끼리 유사도 0.9, 다른 주제 0.1, 주제 0의 관련도가 높음, k=4): λ=1.0·0.7이면 선택 [0,1,2,3] 모두 주제 0(관련도 합 3.42). λ=0.5·0.3이면 [0,8,1,2]로 **주제 1 항목이 하나 끼어들고** 관련도 합은 3.07로 약간 감소. 설명용 가상 데이터.
- **한계(해석)**: 유사도 함수에 크게 의존하고, 항목 수가 많으면 매 단계 모든 후보×선택 집합 유사도를 계산해야 해 비용이 O(k·N). 관련도·유사도 척도를 같은 범위로 정규화해야 λ가 의미가 있다. RAG에서 검색 결과를 다양화할 때도 쓰인다.

## 그림으로 보기
```mermaid
flowchart TD
    S["선택 집합 S 비어 있음"] --> C["후보마다 점수 = λ·관련도 − (1−λ)·S와의 최대 유사도"]
    C --> P["점수 최대 항목 추가"]
    P --> K{"k개 찼나?"}
    K -->|"아니오"| C
    K -->|"예"| E["목록 완성"]
```
```mermaid
flowchart LR
    L1["λ = 1<br/>관련도 순"] --- L2["λ = 0.5<br/>절충"] --- L0["λ = 0<br/>최대 다양성"]
```

## 예시
```python
def mmr(rel, sim, k, lam):
    sel, cand = [], list(range(len(rel)))
    while len(sel) < k:
        best = max(cand, key=lambda i: lam*rel[i] - (1-lam)*(max(sim[i][j] for j in sel) if sel else 0))
        sel.append(best); cand.remove(best)
    return sel
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| MMR | 관련도 − 중복도, 탐욕적 재순위화 |
| [주제 다양화](#topic-diversification) | 목록 내 유사도를 낮추도록 주제 비율을 조정하는 다른 재순위화 |
| [정확도-다양성 트레이드오프](#accuracy-diversity-tradeoff) | MMR이 다루는 문제 |

## 더 읽을거리
- [The Use of MMR, Diversity-based Reranking for Reordering Documents (슬라이드, Bilkent CS533)](http://www.cs.bilkent.edu.tr/~canf/CS533/hwSpring14/eightMinPresentations/presentationMMR.pdf) — 개요·λ 해석·평가 요약.
- [Maximal Marginal Relevance (Medium, A. Dergunov)](https://medium.com/@adergunov/maximal-marginal-relevance-144c23b42be5) — 식 설명(검색 결과로만 확인).
