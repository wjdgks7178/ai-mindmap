# default_environment

> TFDV 스키마에서 **모든 특징이 기본으로 속하는 환경 목록**. 예: `TRAINING`과 `SERVING`을 모두 등록한다.

## 쉽게 말하면
학교 전체 규칙에 "모든 학년 적용"이라고 적어 두고, 예외가 있는 항목만 따로 빼는 방식이다.

## 자세히
(TFDV 시작 문서 직접 확인.)
- 기본 설정은 파이프라인의 모든 데이터셋이 **하나의 스키마**를 따른다고 가정한다.
- 환경으로 변형을 표현한다: `default_environment`, `in_environment`, `not_in_environment`.
```python
schema.default_environment.append('TRAINING')
schema.default_environment.append('SERVING')
```
- 이렇게 해 두면 모든 특징이 두 환경 모두에 있다고 간주되고, 예외(예: 라벨)만 [not_in_environment](#not-in-environment)로 뺀다.
- 검증할 때는 `tfdv.validate_statistics(stats, schema, environment='SERVING')`로 환경을 지정한다.

## 그림으로 보기
```mermaid
stateDiagram-v2
  [*] --> 스키마
  스키마 --> TRAINING: tips 포함
  스키마 --> SERVING: tips 제외(not_in_environment)
```

## 예시
라벨 `tips`는 학습에만 있으므로 default는 두 환경, tips만 SERVING에서 제외.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| default_environment | 기본 소속 환경 |
| [not_in_environment](#not-in-environment) | 특정 환경에서 제외 |

## 더 읽을거리
- [TFDV: Get started](https://www.tensorflow.org/tfx/data_validation/get_started) — 직접 읽음.
