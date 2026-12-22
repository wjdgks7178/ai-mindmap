# 노름·빈도 진단

> 아이템 임베딩의 **노름(길이)과 학습 빈도**를 나란히 보고, "노름은 큰데 빈도는 낮은" 이상 항목이나 노름이 인기만 반영하는지 점검하는 진단.

## 쉽게 말하면
선수 몸무게와 출전 횟수를 같이 보면 "경기를 거의 안 뛰었는데 몸집만 큰" 선수를 찾을 수 있다. 임베딩도 길이와 등장 횟수가 맞는지 확인한다.

## 자세히
- **알려진 경향(근거)**: 임베딩 크기는 아이템 인기와 높은 상관을 보인다(arXiv 2308.11288 초록; 같은 논문 표에서 BPR 기준 상관이 약 0.62~0.71이라는 2차 요약). 이 글은 상관값을 직접 확인하지 못했다.
- **진단 절차(해석)**: ① 아이템별 학습 등장 횟수와 임베딩 노름 계산 ② 산점도·피어슨/스피어먼 상관 ③ 노름 상위인데 빈도 하위(이상 징후), 빈도 상위인데 노름 하위 점검.
- **원인 후보**: 초기화·정규화·손실(예: 코사인 손실의 직교 업데이트로 노름 성장, 2026년 두 arXiv 논문 요약 기준)·데이터 누수.
- **조치**: 서빙에서 [노름 정규화](#embedding-normalization-cosine), 훈련에서 [L2 정규화](#l2-regularization-embeddings) 조정.

## 그림으로 보기
```mermaid
flowchart LR
    E["아이템 임베딩"] --> N["노름"]
    L["학습 로그"] --> F["빈도"]
    N --> C["상관·산점도"]
    F --> C --> A["이상 항목 목록"]
```
```mermaid
flowchart TD
    Q1["노름↑ 빈도↓"] --> R1["의심: 학습 불안정·누수"]
    Q2["노름↓ 빈도↑"] --> R2["의심: 과도한 정규화"]
```

## 예시
```python
norms = np.linalg.norm(item_emb, axis=1)
freq = np.bincount(train_items, minlength=n_items)
print(np.corrcoef(np.log1p(freq), norms)[0,1])
suspects = np.where((norms > np.percentile(norms,95)) & (freq < np.percentile(freq,20)))[0]
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 노름·빈도 진단 | 길이와 빈도의 관계 점검 |
| 인기 편향 지표 | 추천 결과 쏠림 측정 |
| [임베딩 정규화](#embedding-normalization-cosine) | 해결 방법 |

## 더 읽을거리
- [Test Time Embedding Normalization for Popularity Bias Mitigation (arXiv 2308.11288)](https://arxiv.org/abs/2308.11288) — 크기-인기 상관.
