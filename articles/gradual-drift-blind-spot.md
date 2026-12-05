# 점진적 드리프트의 사각지대

> 드리프트 검사를 **어제와만 비교**하면, 하루 변화가 임계값보다 작은 *서서히 쌓이는 변화*는 영원히 경고 없이 지나간다. 한 달이 지나 분포가 크게 달라져도 매일의 비교는 모두 "정상"이다.

## 쉽게 말하면
체중이 매일 50g씩 늘어도 "어제보다 3kg 늘었나?"만 확인하면 계속 "정상"이다. 한 달 뒤 1.5kg이 늘어난 건 *한 달 전과 비교*해야 보인다. 어제와의 비교는 급변에 강하고, 서서히 변하는 것에는 약하다.

## 자세히
(출처: TFDV "Get started" 문서에서 `previous_statistics` 방식의 정의를 열어 확인하고, 사각지대 자체는 이 세션에서 숫자로 직접 계산해 확인. 2026-12-05. 문서가 이 한계를 명시한 것은 아니며 아래 해석은 일반 지식이다.)
- **TFDV 방식**: `previous_statistics`로 *한 시점 전*의 통계를 넘기고, `drift_comparator`의 임계값(예: `infinity_norm.threshold = 0.01`)을 넘으면 이상 보고(문서).
- **계산 예(직접 계산)**: 범주 A의 비율이 매일 0.5%p씩 증가(20% → 30일 뒤 35%). 하루 단위 L-infinity 거리는 최대 **0.005**로 임계값 0.01 **미만 → 매일 정상**. 그런데 *30일 전과 비교*하면 거리 **0.15**로 임계값을 크게 초과. 같은 데이터인데 비교 기준만 바꾸니 결과가 정반대다.
- **원인**: 드리프트는 *변화율*을 보는 검사이고, 누적 변화량이 아니다. 임계값을 낮추면 일상 변동이 오경보가 되는 문제가 따른다.
- **보완책(일반 지식)**: ① *고정 기준선*(예: 학습 시점 통계)과도 정기 비교 ② 여러 간격(1일, 7일, 30일)의 이전 통계로 중복 검사 ③ 통계의 추세를 대시보드로 모니터링(평균·비율의 시계열) ④ 누적 변화용 별도 임계값 ⑤ 서빙-학습 [skew 검사](#serving-statistics-argument)를 병행.
- **연결**: 이 구멍은 [임계값 정하기](#threshold-calibration)와 함께 고민해야 한다. 임계값을 일 변동 폭보다 낮추면 오경보, 높이면 점진 변화를 놓치기 때문이다.

## 그림으로 보기
```mermaid
flowchart LR
  D0["0일 20%"] --> D1["1일 20.5%"] --> D2["2일 21%"] --> DN["30일 35%"]
  D1 -.->|"하루 변화 0.005 < 0.01: 정상"| D2
  D0 -.->|"30일 변화 0.15 > 0.01: 이상"| DN
```
```mermaid
flowchart TD
  A["전일 비교만"] --> B["급변 탐지 O"]
  A --> C["점진 변화 탐지 X"]
  D["고정 기준선·장기 비교 추가"] --> E["점진 변화도 탐지"]
```

## 예시
```python
# 개념 코드: 전일 비교 + 30일 전 비교 + 학습 기준선 비교를 각각 실행
for name, ref in {"prev": day_before, "month": day_30_ago, "baseline": train_stats}.items():
    anoms = tfdv.validate_statistics(statistics=today_stats, schema=schema,
                                     previous_statistics=ref)
    report(name, anoms)
```
(스키마의 `drift_comparator`는 하나의 임계값을 가지므로, 서로 다른 기준을 쓰려면 스키마를 복사해 임계값을 바꿔 쓰는 방식을 고려한다. 제안이며 이 세션에서는 확인하지 않음.)

## 헷갈리는 것과 비교
| 개념 | 설명 |
|---|---|
| 점진적 드리프트 | 작은 변화가 오래 쌓임 |
| 급격한 드리프트 | 하루 만에 크게 변함(전일 비교가 잡음) |
| [previous_statistics](#previous-statistics-argument) | 비교 기준이 무엇이냐가 결과를 좌우 |
| [skew](#tfdv-skew-comparator) | 학습 기준선과의 차이를 보는 또 다른 창 |

## 더 읽을거리
- [TFDV — Get started](https://www.tensorflow.org/tfx/data_validation/get_started) — `previous_statistics`·`drift_comparator` 사용법(열어 확인).
