# skew 비교용 식별자 설계

> 학습(오프라인) 경로와 서빙(온라인) 경로가 같은 입력에 같은 특징 값을 만드는지 비교하려면, 두 경로의 레코드를 짝지을 **식별자(키)** 가 필요하다. 어떤 키·시점으로 짝지을지 정하는 설계.

## 쉽게 말하면
쌍둥이 공장 두 곳이 같은 주문서로 같은 제품을 만드는지 비교한다고 하자. "주문 번호"가 같은 제품끼리 짝지어 놓아야 비교할 수 있다. 번호가 없거나 중복이면 엉뚱한 제품끼리 비교해서 불일치가 가짜로 생긴다.

## 자세히
- **도구가 요구하는 것**: TensorFlow Data Validation의 `DetectFeatureSkew`는 `identifier_features`(짝짓는 데 쓰는 특징 이름)를 필수로 받는다. 같은 식별자 값을 가진 학습·서빙 예제를 짝지어 특징 값이 다른 쌍을 찾고, `sample_size`개의 어긋난 쌍을 결과에 담는다. `features_to_ignore`로 비교 제외, `float_round_ndigits`로 소수 반올림 후 비교(부동소수 오차를 오경보에서 제외)를 지정한다(문서 v1.16.1, 2026-12 열람).
- **중복 식별자**: 기본은 식별자가 유일하다고 가정한다. `allow_duplicate_identifiers=True`면 중복 값도 비교하되 같은 식별자의 예제가 모두 메모리에 들어가야 하고 집계는 비교한 쌍 기준이다.
- **식별자 설계 원칙(일반 실무 정리)**:
  1. **예측 요청 ID**가 가장 좋다. 서빙 시 요청마다 발급해 로그에 남기고 학습 재생(replay) 때 같은 ID를 쓴다.
  2. 요청 ID가 없으면 **엔티티 키+시각**(사용자 ID, 이벤트 시각)을 쓰되, 시각 해상도를 정하고 재전송·재시도로 같은 키가 여럿 생기는 경우를 처리한다.
  3. 시각은 **포인트 인 타임**으로 맞춘다. 서빙이 본 시점 이후의 값을 오프라인이 가져오면 시간 누수(temporal leakage)로 가짜 skew가 생긴다(arXiv 2026 특징 신선도 논문에서 포인트 인 타임 조인이 한 가지 skew 원인을 해결한다고 설명).
  4. 분포 수준 비교(BigQuery ML `ML.VALIDATE_DATA_SKEW`는 서빙 통계와 학습 통계를 비교)와 달리 **행 단위 비교**는 키가 정확해야 한다.
- **결과 해석**: 어긋난 특징 비율, 어긋난 쌍 샘플을 보고 원인을 가른다 — 조인 키 문제, 시각 불일치, 코드 경로 차이(오프라인·온라인 변환 로직이 다름), 데이터 지연.
- **개인정보**: 식별자에 사용자 ID를 쓰면 가명 ID로 한다([로그 필드 허용 목록·가명화](#log-field-allowlist-pseudonymization)).

## 그림으로 보기
```mermaid
flowchart LR
A["서빙 로그 특징 값"] --> C["식별자로 짝짓기"]
B["오프라인 재계산 특징 값"] --> C
C --> D{"값이 같은가"}
D -->|"같음"| E["일치"]
D -->|"다름"| F["skew 쌍 샘플 저장"]
F --> G["키·시각·코드 경로 원인 분석"]
```

## 예시
- 예측 서버가 `request_id`와 사용한 특징값을 로그에 남김 → 같은 `request_id`, 같은 시각 기준으로 배치 파이프라인이 특징을 재계산 → `identifier_features=['request_id']`로 비교, `float_round_ndigits=4`로 소수 오차 무시 → 어긋난 특징 상위 5개 확인.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 행 단위 skew 비교 | 식별자로 짝지어 값 하나하나 비교 |
| 분포 skew 검사 | 통계만 비교, 키 불필요 |
| [학습-서빙 불일치](#training-serving-skew) | 현상 자체. 이 노드는 비교 설계 |
| 데이터 드리프트 | 시간에 따른 분포 변화(학습-서빙 짝과 무관) |

## 더 읽을거리
- [TFDV DetectFeatureSkew](https://www.tensorflow.org/tfx/data_validation/api_docs/python/tfdv/DetectFeatureSkew) — 식별자 특징 기반 행 단위 skew 감지 API
- [BigQuery ML: ML.VALIDATE_DATA_SKEW](https://docs.cloud.google.com/bigquery/docs/reference/standard-sql/bigqueryml-syntax-validate-data-skew) — 분포 수준의 서빙·학습 비교(검색 결과 요약 수준만 확인)
