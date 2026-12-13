# 공유 문자열 도메인

> 공유 문자열 도메인은 스키마 **최상위에 이름을 붙여 정의한 허용 값 목록**이다. 여러 특징이 `domain: "이름"`으로 같은 목록을 참조하므로, 값 목록을 한 곳에서 고치면 모두에 반영된다.

## 쉽게 말하면
"결제 수단: 카드, 현금, 계좌이체"라는 선택지를 설문 문항 열 곳에 일일이 복사해 두면, 새 선택지를 추가할 때 열 곳을 고쳐야 한다. 선택지 묶음에 이름을 붙여 놓고 각 문항이 그 이름을 가리키게 하면 한 번만 고치면 된다.

## 자세히
(`schema.proto`와 TFDV 시작 문서를 직접 읽었다.)
- **정의(proto)**: `Schema.string_domain`은 "특징들에서 참조되는 문자열 도메인" 목록이다. 각 `StringDomain`은 `name`(스키마 수준에서 정의되면 **필수이고 스키마 안에서 유일**)과 `value`(도메인에 나타나는 값들)를 가진다.
- **참조(proto)**: 특징은 `domain: "payment_type"`처럼 이름으로 참조한다. 주석에 **"TFDV는 최상위에서 문자열 도메인만 지원한다"**고 적혀 있고, 최상위 int·float 도메인은 지원되지 않는다(TODO로 남아 있음). 반면 특징 안에 직접 쓰는 인라인 도메인은 Int·Float·String·Bool·Struct 등이 가능하다.
- **문서 예시**: 필수 문자열 특징 `payment_type`이 `domain: "payment_type"`을 가리킨다. 데이터에 도메인 밖 값(예: `Prcard`)이 1% 미만 있으면 이상(`Unexpected string values`)이 나오고, 의도된 값이면 `tfdv.get_domain(schema, 'payment_type').value.append('Prcard')`로 추가한다. 실제 오류면 데이터를 고친다.
- **이상 유형**: 허용 값 밖의 문자열은 `ENUM_TYPE_UNEXPECTED_STRING_VALUES`다([이상 목록](#anomalies-proto-type-list)).
- **언제 공유로 쓰나(일반 원칙)**: 같은 범주 값(국가 코드, 상태 코드)을 여러 특징이 쓰거나, 학습·서빙 스키마가 같은 목록을 공유할 때. 허용 값이 너무 많으면(예: 사용자 ID) 도메인 대신 다른 제약이 낫다.
- **`is_categorical`**: proto에 필드가 있으나 "현재 사용되지 않음"으로 표시되어 있다.

## 그림으로 보기
```mermaid
flowchart TD
  D["최상위 StringDomain<br/>name: payment_type<br/>값: 카드·현금·계좌이체"]
  F1["특징 payment_type"] --> D
  F2["특징 prev_payment_type"] --> D
  F3["특징 refund_type"] --> D
```
```mermaid
flowchart LR
  N["새 값 Prcard 등장"] --> Q{"의도된 값?"}
  Q -- 예 --> A["도메인에 value 추가"]
  Q -- 아니오 --> B["데이터 수정"]
```

## 예시
```python
dom = tfdv.get_domain(schema, "payment_type")
dom.value.append("Prcard")   # 새 값을 허용 목록에 추가
```
- 여러 특징이 `payment_type` 도메인을 쓰는 경우 한 줄 수정으로 모두 허용된다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 공유(최상위) 문자열 도메인 | 이름으로 여러 특징이 참조 |
| 인라인 `string_domain` | 한 특징 안에 직접 정의 |
| [의미 도메인](#semantic-domains) | 값의 의미(URL·시간 등) |
| [새 범주와 모델 인코딩](#new-category-model-encoding) | 새 값을 허용할 때 모델에 미치는 영향 |

## 더 읽을거리
- [schema.proto — tensorflow/metadata](https://github.com/tensorflow/metadata/blob/master/tensorflow_metadata/proto/v0/schema.proto) — StringDomain 정의(직접 읽음)
- [Get started with TFDV](https://www.tensorflow.org/tfx/data_validation/get_started) — payment_type 예시(직접 읽음)
