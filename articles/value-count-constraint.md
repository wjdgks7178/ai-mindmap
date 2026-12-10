# 값 개수 규칙 (value_count)

> 스키마에서 **예제 하나에 특징 값이 최소·최대 몇 개 있어야 하는지** 정하는 규칙.

## 쉽게 말하면
주문서에서 "수취인 주소는 정확히 1개"라고 정하는 것이다.

## 자세히
(TFDV 문서 직접 확인.)
```
value_count { min: 1 max: 1 }
```
- `tfdv.infer_schema`는 기본으로 필수 특징의 `value_count.min == max`이면 **특징 모양(shape)** 을 추론한다. 끄려면 `infer_feature_shape=False`.
- 스키마 추론은 보수적 휴리스틱을 쓰며 **추론된 스키마를 검토하고 보강하라**고 문서가 강조한다.
- 리스트형 특징은 min과 max를 다르게 둔다.

## 그림으로 보기
```mermaid
flowchart LR
  V["예제의 값들"] --> C{"min &lt;= 개수 &lt;= max?"}
  C -->|예| OK["정상"]
  C -->|아니오| AN["이상"]
```

## 예시
`payment_type`은 값 1개, `tags`는 0~10개.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| value_count | 예제당 값 개수 |
| [presence](#feature-presence-constraint) | 특징이 있는 예제 비율 |

## 더 읽을거리
- [TFDV: Get started](https://www.tensorflow.org/tfx/data_validation/get_started) — 직접 읽음.
