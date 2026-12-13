# in/not_in 서로소 규칙

> TFDV 스키마에서 한 특징의 `in_environment` 목록과 `not_in_environment` 목록은 **서로 겹치면 안 된다(서로소).** 같은 환경 이름이 양쪽에 있으면 "있다"와 "없다"가 동시에 선언되어 의미가 모호해진다.

## 쉽게 말하면
회의실 예약표에 "A팀은 월요일 사용 가능"과 "A팀은 월요일 사용 불가"가 동시에 적혀 있으면 어느 쪽이 맞는지 알 수 없다. 두 명단이 겹치지 않아야 규칙이 하나로 정해진다.

## 자세히
(`tensorflow/metadata`의 `schema.proto` 주석을 직접 읽었다. 판정 로직은 주석의 식을 그대로 코드로 옮겨 직접 돌려 확인했다.)
- **proto 주석**: `in_environment` — "이 특징이 존재하는 환경 목록. `not_in_environment`와 **서로소여야 한다**." 특징이 환경 `foo`에 있다는 것은 **("foo"가 `in_environment` 또는 `default_environment`에 있고) AND ("foo"가 `not_in_environment`에 없음)** 이라는 뜻이다. `not_in_environment`도 "`in_environment`와 서로소여야 한다"고 적혀 있다.
- **기본 환경(proto)**: `Schema.default_environment`는 특징별 기본 환경이다. 표준 시나리오에서는 특징의 99%가 `TRAINING`·`SERVING`에 있고, 라벨(과 가중치)은 `TRAINING`에만 있다. 변형 예: `TRAINING_MOBILE`/`SERVING_MOBILE`, 앙상블의 `SERVING_INITIAL`/`SERVING_ENSEMBLE`.
- **직접 확인한 판정표** (기본 환경 = TRAINING, SERVING)

| in | not_in | TRAINING | SERVING | LABELENV |
|---|---|---|---|---|
| [] | [] | 있음 | 있음 | 없음 |
| [] | [SERVING] | 있음 | 없음 | 없음 |
| [SERVING] | [SERVING] (겹침!) | 있음 | **없음** | 없음 |
| [TRAINING] | [] | 있음 | 있음 | 없음 |
| [LABELENV] | [] | 있음 | 있음 | **있음** |

  세 번째 행처럼 겹치게 쓰면 식상 `not_in`이 이겨 SERVING에 "없음"으로 계산되지만, 작성자는 "있다"고 의도했을 수 있다. 서로소 규칙은 이런 **의도와 결과의 어긋남**을 막으려는 약속이다.
- **관리 팁(일반 원칙)**: 스키마를 고치는 스크립트나 CI에 "두 목록의 교집합이 비었는가" 검사를 넣는다. 한 환경에 대해서는 `in`에 추가하기 전에 `not_in`에서 먼저 지운다. 예외가 늘어나면 [환경 예외 관리](#environment-exception-hygiene)처럼 사유·담당자를 기록한다.

## 그림으로 보기
```mermaid
flowchart TD
  E["환경 foo"] --> A{"foo가 not_in?"}
  A -- 예 --> N["특징 없음"]
  A -- 아니오 --> B{"foo가 in 또는 default?"}
  B -- 예 --> Y["특징 있음"]
  B -- 아니오 --> N
```
```mermaid
flowchart LR
  I["in_environment"] -. 교집합 비어야 함 .- O["not_in_environment"]
```

## 예시
```python
f = tfdv.get_feature(schema, "tips")
assert not set(f.in_environment) & set(f.not_in_environment), "서로소 위반"
```
- 라벨 특징은 `not_in_environment = ['SERVING']`만 두고 `in_environment`에는 `SERVING`을 넣지 않는다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| `default_environment` | 모든 특징의 기본 소속 환경 |
| `in_environment` | 기본 외에 추가로 존재하는 환경 |
| `not_in_environment` | 기본에서 제외할 환경 |
| [환경 예외 관리](#environment-exception-hygiene) | 예외가 쌓이는 것을 통제하는 운영 규칙 |

## 더 읽을거리
- [schema.proto — tensorflow/metadata](https://github.com/tensorflow/metadata/blob/master/tensorflow_metadata/proto/v0/schema.proto) — 환경 필드 주석(직접 읽음)
- [Get started with TFDV — 스키마 환경](https://www.tensorflow.org/tfx/data_validation/get_started) — tips 예시(직접 읽음)
