# ANN 인덱스 서빙

> 투타워 추천에서 **후보 아이템의 임베딩을 오프라인으로 미리 계산해 인덱스에 넣어 두고**, 요청이 올 때 쿼리 임베딩만 즉석 계산해 근사 최근접 이웃(ANN)으로 수백 개 후보를 밀리초 단위로 찾는 구조.

## 쉽게 말하면
도서관 책마다 미리 청구기호(임베딩)를 붙여 서가(인덱스)에 정리해 두고, 손님이 오면 질문(쿼리)만 청구기호로 바꿔 가까운 서가 칸을 빠르게 훑어 후보를 꺼낸다. 책 수백만 권을 하나하나 비교하지 않는다.

## 자세히
(Yang 등, "Mixed Negative Sampling for Learning Two-tower Neural Networks in Recommendations", WWW'20 Companion, §3.2 기준)
- **쿼리 임베딩**: 사용자 실시간 변화를 반영하려고 **왼쪽(쿼리) 타워로 요청 시점에 즉석 계산**.
- **후보 앱 임베딩**: **오프라인에서 계산해 인덱스**에 저장.
- **검색**: 빠른 최근접 이웃 검색 서비스가 임베딩 공간에서 상위 K개 후보를 가져온다. 인덱스는 오프라인에서 **양자화 해싱과 트리 탐색**으로 만들어, 수백만 앱 코퍼스에서 **수백 개 후보를 실시간**으로 가져온다(논문).
- **점수**: 두 임베딩의 내적 → 학습 거리와 인덱스 거리를 맞춰야 한다([ANN 거리 호환성](#ann-metric-compatibility)).
- **장점**: 아이템 수에 거의 무관한 지연, 신규 아이템은 인덱스에 추가(아이템 타워로 임베딩 계산).
- **트레이드오프(해석)**: 근사 검색이라 재현율 손실, 인덱스 갱신 지연.

## 그림으로 보기
```mermaid
flowchart LR
    I["아이템 피처"] --> IT["아이템 타워"] --> IDX["ANN 인덱스 (오프라인)"]
    Q["사용자·문맥"] --> QT["쿼리 타워 (요청 시)"] --> S["ANN 검색"]
    IDX --> S --> C["후보 수백 개"]
```
```mermaid
flowchart TD
    O["오프라인: 아이템 임베딩 계산·인덱싱"] --- N["온라인: 쿼리 임베딩 + 검색"]
```

## 예시
```python
import faiss
index = faiss.IndexFlatIP(64); index.add(item_embs)       # 오프라인
scores, ids = index.search(query_emb[None, :], 200)        # 온라인
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| ANN 서빙 | 미리 인덱싱 + 근사 검색 |
| 전수 내적 | 정확하지만 느림 |
| 랭킹 단계 | 후보를 정교하게 재정렬 |

## 더 읽을거리
- [Mixed Negative Sampling for Learning Two-tower Neural Networks (WWW'20)](https://yangli-cs-ucsb.github.io/paper/www20_yang.pdf) — 인덱싱·서빙.
