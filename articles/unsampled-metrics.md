# 비샘플링 지표

> 정답 항목을 **전체 후보(카탈로그 전부)** 사이에서 순위 매겨 계산한 지표(전체 순위 지표, exact metrics). 무작위로 뽑은 일부 후보만 쓰는 "샘플링 지표"와 달리 알고리즘 간 우열이 일관된다.

## 쉽게 말하면
전교 1,000명 중 내 등수를 재는 대신 "무작위로 뽑은 99명 + 나"만으로 등수를 재면 빠르지만, 누가 더 공부를 잘하는지가 뒤집힐 수 있다. 샘플로는 "상위권에서의 정밀도"와 "중하위권에서의 안정성"을 구분하지 못하기 때문이다. 전체 후보로 재는 것이 비샘플링(전체 순위) 지표다.

## 자세히
(Rendle, "Evaluation Metrics for Item Recommendation under Sampling", arXiv 1912.02263 — PDF를 변환해 읽음. 같은 주제의 KDD 2020 논문 "On Sampled Metrics for Item Recommendation"은 Krichene·Rendle)
- **샘플링 지표란**: 카탈로그가 크면 전체 순위가 비싸서, 무작위 비정답 m개 + 정답만 순위를 매겨 지표를 계산한다. 논문은 이것이 **정확한 지표와 일관되지 않는다**고 보인다. "A가 B보다 낫다"는 상대적 결론이 기댓값에서조차 유지되지 않는다.
- **장난감 예**: n=10,000개 항목, 평가 5회, 정답 하나씩. 알고리즘 A는 매번 100위, B는 [40, 40, 8437, 9266, 4482]위, C는 [212, 2, 743, 5342, 1548]위. 전체 지표: AUC는 A 0.990 > C 0.843 > B 0.555, AP는 C 0.101 > A·B 0.010, Recall@10은 C만 0.200. 같은 전체 지표에서 A와 B의 AP가 같은데, 샘플링 AP에서는 A가 약 2배 좋다고 나온다.
- **샘플 크기별 뒤집힘**: 평균정밀도 순위가 샘플 크기에 따라 달라진다(m < 50에서 A>C>B, m≈200에서 A>B>C, m≈500에서 C>A>B, 큰 m에서 C>A=B). Recall은 더 불안정해, **10,000개 중 약 5,000개**를 뽑아야 믿을 만한 결과가 나온다고 한다.
- **AUC만 일관**: AUC는 순위에 선형이라 샘플링 기댓값이 정확한 AUC와 같다(불편추정). 샘플이 작아질수록 모든 지표가 AUC처럼 행동(선형화)한다.
- **후속 연구**: 보정 방법(편향·MSE 최소화)이 제안됐다(Krichene·Rendle, 검색 결과로만 확인). 신경망 순차 추천 모델 연구가 더 많은 데이터셋에서 같은 결과를 확인했다고 보고(검색 결과).
- **실무 지침**: 항목 수가 수만 개 정도면 GPU 행렬곱으로 전체 순위 계산이 가능하니 비샘플링 지표를 쓰고, 불가피하면 샘플 크기와 보정 방법을 함께 보고한다.

## 그림으로 보기
```mermaid
flowchart LR
    A["전체 n개 항목 점수화"] --> B["정답 순위 r"]
    B --> C["Recall·NDCG·AP 계산<br/>비샘플링"]
    D["무작위 m개 + 정답"] --> E["샘플 내 순위 r~"]
    E --> F["샘플링 지표<br/>정확한 지표와 불일치 가능"]
```
```mermaid
flowchart TD
    S["샘플 크기 m 증가"] --> T["지표 순서 뒤집힘"]
    T --> U["m이 충분히 커야 안정"]
```

## 예시
```python
scores = user_vecs @ item_vecs.T          # (사용자 × 전체 항목)
rank = (scores > scores[range(n_u), target][:,None]).sum(1) + 1
recall10 = (rank <= 10).mean()            # 비샘플링 Recall@10
```
후보 1만~수십만이면 배치로 나눠 계산할 수 있다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 비샘플링(전체 순위) | 정확, 계산 비쌈 |
| 샘플링 지표(예: 정답+99 비정답) | 빠르지만 우열이 뒤집힐 수 있음 |
| AUC | 샘플링에서도 일관되지만 상위 순위를 덜 중시 |
| [평균 백분위 순위](#mean-percentage-ranking) | 전체 순위를 쓰는 비샘플링 지표의 예 |

## 더 읽을거리
- [Evaluation Metrics for Item Recommendation under Sampling (arXiv 1912.02263)](https://arxiv.org/pdf/1912.02263) — 직접 읽은 핵심 출처.
- [On Sampled Metrics for Item Recommendation (Google Research)](https://research.google/pubs/on-sampled-metrics-for-item-recommendation/) — 검색 결과로만 확인. KDD 2020.
