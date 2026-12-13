# 최대 차이 범주 보고

> L-무한대(L-infinity) 거리로 두 범주 분포를 비교할 때, 숫자 하나(최대 차이)만 알리면 "무엇이 달라졌는지" 모른다. TFDV는 **가장 크게 달라진 범주 값**을 이상 메시지에 함께 적어 준다.

## 쉽게 말하면
"설문 응답 분포가 지난달과 달라졌어요"라는 말만 들으면 어디를 봐야 할지 모른다. "현금 응답이 6%p 늘었어요"라고 가리켜 주면 곧바로 원인을 찾을 수 있다. 최대 차이 범주 보고는 이 "어디"를 알려 주는 장치다.

## 자세히
(TFDV 시작 문서를 직접 읽었고, 계산 예시는 직접 돌려 확인했다.)
- **L-무한대 거리**: 두 분포에서 범주별 상대 빈도 차이의 **절댓값 중 최댓값**이다. 범주 하나라도 크게 변하면 값이 커진다. 범주형 특징 전용이며 숫자형은 [젠슨-섀넌 발산](#jensen-shannon-divergence)으로 본다(문서 주석).
- **문서의 이상 메시지 예시**: `payment_type  High L-infinity distance between serving and training  The L-infinity distance between serving and training is 0.0435984 (up to six significant digits), above the threshold 0.01. The feature value with maximum difference is: Cash`. 즉 거리, 임계값, **최대 차이를 낸 값(`Cash`)** 을 함께 보여 준다.
- **설정(문서)**: 스키마의 `skew_comparator.infinity_norm.threshold = 0.01`(학습-서빙 치우침), `drift_comparator.infinity_norm.threshold`(날짜 간 드리프트).
- **직접 계산 예(가상 수치)**: 학습 분포 카드 0.60·현금 0.30·기타 0.10, 서빙 분포 카드 0.55·현금 0.36·기타 0.09라면 범주별 차이는 0.05·0.06·0.01이고 **최대는 현금의 0.06**이다. L-무한대 거리는 0.06, 지목되는 범주는 현금이다.
- **쓰는 법(일반 원칙)**: 알림에 "특징 이름 + 거리 + 최대 차이 범주"를 함께 실으면 담당자가 상류 로그에서 해당 값만 조사하면 된다. 한 범주의 차이가 전체 분포를 대표하지는 않으므로 상위 2~3개 범주를 같이 보는 것도 방법이다.

## 그림으로 보기
```mermaid
flowchart LR
  T["학습 분포"] --> C["범주별 |차이|"]
  S["서빙 분포"] --> C
  C --> M["최댓값 = L-∞ 거리"]
  C --> W["최대 차이 범주 = 'Cash'"]
  M --> R["이상 메시지: 거리 + 범주"]
  W --> R
```
```mermaid
flowchart TD
  X["카드 0.05"] 
  Y["현금 0.06 ← 최대"]
  Z["기타 0.01"]
```

## 예시
```python
tfdv.get_feature(schema, "payment_type").skew_comparator.infinity_norm.threshold = 0.01
anoms = tfdv.validate_statistics(train_stats, schema, serving_statistics=serving_stats)
```
- 교육 소재: 두 분포를 손으로 적고 범주별 차이를 계산해 "최대 범주"를 찾아본다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [L-무한대 노름](#l-infinity-norm-categorical) | 최대 범주 차이 한 숫자 |
| 최대 차이 범주 보고 | 그 숫자를 만든 범주를 함께 알림 |
| [젠슨-섀넌 발산](#jensen-shannon-divergence) | 분포 전체의 거리(숫자·범주 모두) |
| [치우침 vs 드리프트](#anomalies-proto-type-list) | 학습-서빙 비교 vs 날짜 간 비교 |

## 더 읽을거리
- [Get started with TFDV — 치우침·드리프트](https://www.tensorflow.org/tfx/data_validation/get_started) — 메시지 예시(직접 읽음)
