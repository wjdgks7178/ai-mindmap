# 최대 차이 값 보고

> TFDV가 스큐·드리프트 이상을 보고할 때 **"차이가 가장 큰 범주 값은 무엇인가"를 메시지에 함께 알려 주는 기능**이다. L-infinity 거리 기준이라, 거리가 임계값을 넘는 순간 그 값이 바로 가장 의심스러운 단서가 된다.

## 쉽게 말하면
설문 응답 비율이 학습 때와 현장에서 다르다는 경고만 뜨면 어디를 봐야 할지 막막하다. TFDV는 "특히 `Cash` 응답의 비율이 가장 크게 달라졌어요"라고 *범인 후보 1순위*를 같이 알려 준다.

## 자세히
(출처: TensorFlow Data Validation "Get started" 문서를 열어 확인, 2026-12-05. 문서의 예시 메시지를 인용·요약했고 직접 실행하지는 않았다.)
- **L-infinity 거리**: 두 데이터셋에서 각 범주 값의 비율 차이 중 **가장 큰 값**이다. 한 범주만 크게 달라져도 거리가 커진다.
- **메시지 예(문서)**: `payment_type  High L-infinity distance between serving and training  The L-infinity distance between serving and training is 0.0435984 (up to six significant digits), above the threshold 0.01. The feature value with maximum difference is: Cash`. 
  - 임계값을 0.01로 설정했고 관측 거리가 약 0.0436이라 이상이 났다.
  - 서빙 데이터에 `Cash` 결제가 훨씬 많다는 가정의 예다.
- **읽는 법**: 거리 숫자는 "얼마나 심한가", `maximum difference` 값은 "어디부터 볼까"를 알려 준다. 해당 범주를 필터링해 원인(업스트림 변경, 신규 사용자군, 전처리 오류 등)을 추적한다(일반 지식).
- **한계**: L-infinity는 **범주형 특성만** 검출한다. 수치형은 `jensen_shannon_divergence`가 필요하며 그때는 메시지 형태가 다를 수 있다(이 세션에서 확인하지 않음).
- **임계값 고르기(일반 지식)**: 너무 낮으면 잦은 오경보, 너무 높으면 놓침이다. 과거 정상 기간의 변동 폭을 측정해 정한다.

## 그림으로 보기
```mermaid
flowchart LR
  A["범주별 비율 차이 계산"] --> M["최댓값 = L-infinity 거리"]
  M --> T{"임계값 초과?"}
  T -->|"예"| R["이상 보고 + 차이가 가장 큰 값 이름"]
  T -->|"아니오"| OK["정상"]
```
```mermaid
flowchart TD
  R["이상 메시지"] --> D["거리 값: 심각도"]
  R --> V["최대 차이 값: 조사 출발점"]
```

## 예시
```text
payment_type  High L-infinity distance between serving and training
 L-infinity distance 0.0435984 > threshold 0.01. Value with maximum difference: Cash
```
대응: `payment_type == 'Cash'` 행의 서빙 로그를 시간대별로 보고, 같은 시점에 결제 모듈이나 데이터 변환 코드가 바뀌었는지 확인한다.

## 헷갈리는 것과 비교
| 개념 | 의미 |
|---|---|
| L-infinity 거리 | 범주별 비율 차이의 최댓값 |
| Jensen-Shannon 발산 | 분포 전체 차이(수치형·범주형 모두) |
| 최대 차이 값 | L-infinity의 원인 후보 범주 |
| [skew comparator](#tfdv-skew-comparator) | 임계값을 적는 위치 |
| [serving_statistics](#serving-statistics-argument) | 서빙 통계를 넘기는 인자 |

## 더 읽을거리
- [TFDV — Get started](https://www.tensorflow.org/tfx/data_validation/get_started) — 스큐 이상 메시지 예시(열어 확인).
