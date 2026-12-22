# 인기도 그룹별 Recall 분해

> 항목을 인기(빈도) 순으로 10개 그룹으로 나누되 **그룹별 총 상호작용 수가 같도록** 나눈 뒤, 전체 Recall@K를 그룹별 기여로 쪼개 "어느 인기 구간의 항목이 점수를 내고 있나"를 보는 진단법.

## 쉽게 말하면
한 학급 평균 점수가 높아도 "상위권 몇 명이 다 올린 점수"일 수 있다. 학생을 성적대별로 10개 반으로 나눠 반별 기여를 보면 하위권이 정말 늘었는지 알 수 있다. 추천에서도 평균 Recall이 높아도 인기 항목만 잘 맞히고 나머지는 못 맞히는 모델이 있다. 그룹별 분해는 이를 드러낸다.

## 자세히
(Wu 외, "On the Effectiveness of Sampled Softmax Loss for Item Recommendation", TOIS 2023, arXiv 2201.02327의 4.3절 — PDF를 변환해 읽음. 방법은 그들이 인용한 선행 연구(참고문헌 [50])를 따른다.)
- **그룹 나누기**: 항목을 빈도 기준 10그룹으로 나누되 각 그룹의 총 상호작용 수가 같게 한다. GroupID가 클수록 차수(인기)가 높다.
- **분해식**: 전체 Recall@20 = Σ_{g=1}^{10} Recall(g). 여기서 Recall(g)는 g번째 그룹에 속한 항목에 대한 Recall 기여(사용자별 추천 목록과 정답 목록의 그룹 g 부분만 센 것).
- **주요 관찰(LightGCN 기준)**
  - BCE, BPR, 소프트맥스(SM)는 높은 차수 항목을 강하게 추천한다. 10번째(최고 인기) 그룹은 항목 공간의 1% 미만(0.65%, 0.83%, 0.83%, 0.22%)인데 전체 Recall의 35% 이상을 낸다. 1번째(최저 인기) 그룹은 항목 공간의 25.51~64.43%를 차지하지만 Recall 기여는 3% 미만.
  - CCL과 SSM은 긴 꼬리(작은 GroupID)에서도 성능이 좋다. CCL은 최하위 그룹에서 4개 중 3개 데이터셋에서 낫고, SSM은 중간·상위 그룹에서 경쟁력이 높아 균형이 좋다. Amazon-Book에서 SSM의 그룹별 기여는 거의 균등하게 분포한다.
  - 긴 꼬리 그룹에서는 pointwise < pairwise < setwise 순으로 좋고, 가장 인기 있는 그룹에서는 이 순서가 뒤집혀 pointwise 손실이 보수적으로 인기 항목만 추천함을 시사한다.
- **피드백 루프**: 논문은 추천 시스템의 피드백 루프가 시간이 지날수록 인기 편향을 더 키워 마태 효과로 이어진다고 경고한다.
- **쓰는 법**: 새 모델의 평균 Recall뿐 아니라 그룹별 Recall 막대그래프를 함께 보고한다. 인기 편향 완화 기법(예: [logQ 보정](#logq-correction), [인기 거듭제곱 샘플링](#tempered-popularity-sampling))의 효과 확인에도 쓴다.

## 그림으로 보기
```mermaid
flowchart TD
    I["전체 항목"] --> S["빈도순 정렬"]
    S --> G["10그룹 분할<br/>그룹당 상호작용 수 동일"]
    G --> R["그룹별 Recall 기여 계산"]
    R --> P["합 = 전체 Recall@K"]
```
```mermaid
flowchart LR
    A["인기 편향 모델"] --> A1["그룹10: 기여 35%+"]
    A --> A2["그룹1: 기여 3% 미만"]
    B["균형 모델"] --> B1["그룹별 기여 고르게"]
```

## 예시
```python
# item_pop: 항목별 학습 상호작용 수, hits[i]: 항목 i를 맞힌 사용자 수 합
order = np.argsort(item_pop)
cum = np.cumsum(item_pop[order]) / item_pop.sum()
group = np.minimum((cum * 10).astype(int), 9)     # 0..9, 상호작용 수가 거의 같게
contrib = [hits[order][group == g].sum() / total_relevant for g in range(10)]
```
막대그래프로 그룹 0(희귀)~9(인기)를 그리면 긴 꼬리 성능이 보인다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 평균 Recall | 전체 한 숫자 |
| 그룹별 Recall | 인기 구간별 기여로 쪼갠 것 |
| 항목 수 균등 그룹 | 상위 그룹은 항목이 아주 적어도 상호작용은 같다 |
| 상호작용 균등 그룹 | 이 글의 방식. 인기 그룹이 항목 수가 적게 나뉨 |

## 더 읽을거리
- [On the Effectiveness of Sampled Softmax Loss for Item Recommendation (arXiv 2201.02327)](https://arxiv.org/pdf/2201.02327) — 4.3절, 직접 읽음.
