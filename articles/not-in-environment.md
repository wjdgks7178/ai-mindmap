# not_in_environment

> TFDV 스키마에서 **특정 특징을 어떤 환경(예: SERVING)에서는 없어도 정상**으로 표시하는 필드.

## 쉽게 말하면
식당 규칙에서 "모든 직원은 앞치마 착용, 단 계산대 직원 제외"처럼 예외를 두는 것이다.

## 자세히
(TFDV 문서 직접 확인.)
- 사례: 라벨로 쓰는 `tips`는 학습 때 필요하고 검증도 해야 하지만 서빙 데이터에는 없다. 환경을 지정하지 않으면 서빙 검증에서 **누락 이상**으로 보고된다.
```python
tfdv.get_feature(schema, 'tips').not_in_environment.append('SERVING')
serving_anomalies = tfdv.validate_statistics(serving_stats, schema, environment='SERVING')
```
- 반대 표현은 `in_environment`(특정 환경에만 존재).
- 예외가 늘면 스키마 규칙이 무뎌지므로 사유를 기록한다.

## 그림으로 보기
```mermaid
stateDiagram-v2
  [*] --> 스키마
  스키마 --> TRAINING: tips 포함
  스키마 --> SERVING: tips 제외(not_in_environment)
```

## 예시
서빙 요청에 정답 라벨이 오지 않는 것이 정상이라는 사실을 스키마에 선언.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| not_in_environment | 이 환경에선 없어도 됨 |
| in_environment | 이 환경에만 있음 |

## 더 읽을거리
- [TFDV: Get started](https://www.tensorflow.org/tfx/data_validation/get_started) — 직접 읽음.
