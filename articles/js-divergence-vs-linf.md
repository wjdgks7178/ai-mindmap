# Jensen-Shannon 발산 vs L-infinity 거리

> 두 분포(예: 학습 데이터와 서빙 데이터의 특징 분포)가 얼마나 다른지 재는 두 방법. L-infinity는 "가장 크게 달라진 한 칸의 차이"이고, Jensen-Shannon(JS) 발산은 "분포 전체가 얼마나 다른지"를 0~1 사이로 요약한다.

## 쉽게 말하면
두 반의 성적 분포를 비교한다. L-infinity는 "점수대별 인원 비율 중 가장 많이 차이 나는 한 구간"만 본다. JS는 모든 구간의 차이를 합쳐 "두 반이 전체적으로 얼마나 다른 모양인가"를 하나의 점수로 낸다.

## 자세히
(TensorFlow Data Validation 「Get started」 문서를 직접 확인. 계산은 이 노드가 파이썬으로 직접 한 것.)
- **TFDV의 사용(문서)**: 스큐 비교기에서 `infinity_norm.threshold = 0.01`처럼 L-infinity 임계값을 건다. 문서 주석: L-infinity는 **범주형 특징에만** 스큐를 감지하고, `jensen_shannon_divergence` 임계값을 쓰면 **수치형·범주형 모두** 감지한다.
- **정의**: 두 확률 분포 p, q에 대해 L∞ = max|pᵢ − qᵢ|. JS(p,q) = ½·KL(p‖m) + ½·KL(q‖m), m=(p+q)/2. 밑이 2이면 0(동일)~1(완전히 다름). JS는 대칭이고 항상 유한하다(KL은 q가 0일 때 무한대가 될 수 있음).
- **직접 계산한 비교(밑 2)**

| 상황 | L∞ | JS |
|---|---|---|
| 범주 비율 (0.50, 0.30, 0.20) → (0.45, 0.35, 0.20) | 0.050 | 0.0023 |
| 희귀 범주 폭증 (0.99, 0.01) → (0.95, 0.05) | 0.040 | 0.0108 |
| 새 범주 등장 (0.5, 0.5, 0) → (0.5, 0.4, 0.1) | 0.100 | 0.054 |
| 완전 교체 (1, 0) → (0, 1) | 1.0 | 1.0 |

  같은 L∞ 0.05라도 JS는 0.0023~0.0108로 크게 갈린다. 희귀 범주의 5배 증가(0.01→0.05)는 L∞로는 0.04의 작은 수지만 JS는 큰 쪽(0.0108)으로 반응한다.
- **선택 지침(제안)**: ① 범주 수가 적고 "특정 범주 비율이 몇 %p 변했나"를 묻는 경우 L∞가 해석하기 쉽다 ② 수치형은 구간(히스토그램)으로 나눠 JS ③ 임계값 하나를 여러 특징에 적용하려면 척도가 같은 JS(0~1)가 편하다 ④ 두 방법을 같이 쓰면 상호 보완.
- **함정**: 구간 수·범주 수가 달라지면 JS 값도 바뀐다. 표본이 작으면 잡음으로 값이 커진다. 임계값은 정상 기간의 변동 폭으로 정한다.

## 그림으로 보기
```mermaid
flowchart LR
    P["학습 분포 p"] --> L["L-infinity: 최대 한 칸 차이"]
    Q["서빙 분포 q"] --> L
    P --> J["JS: 전체 모양 차이 0~1"]
    Q --> J
```

```mermaid
flowchart TD
    F["특징 종류"] --> C{"범주형만?"}
    C -->|"예, 해석 우선"| A["L-infinity"]
    C -->|"수치형 포함·척도 통일"| B["JS 발산"]
```

## 예시
```python
tfdv.get_feature(schema,'payment_type').skew_comparator.infinity_norm.threshold = 0.01
tfdv.get_feature(schema,'fare').skew_comparator.jensen_shannon_divergence.threshold = 0.05
```
(문법은 TFDV 문서 기준. 임계값은 예시이며 기본값이 아니다.)

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| L-infinity | 가장 큰 한 칸 차이. 쉬움, 범주형용 |
| JS 발산 | 전체 분포 차이. 대칭·유한·0~1 |
| KL 발산 | 비대칭, 무한대 가능 |
| PSI | 금융 쪽에서 쓰는 분포 이동 지수 |
| [학습-서빙 일치 검사](#feature-consistency-check) | 이 지표를 쓰는 상위 작업 |

## 더 읽을거리
- [TensorFlow Data Validation: Get started](https://www.tensorflow.org/tfx/data_validation/get_started) — skew comparator, L-infinity와 JS 설정(직접 확인)
