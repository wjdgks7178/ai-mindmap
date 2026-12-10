# 특징 존재 규칙 (presence)

> 스키마에서 **어떤 특징이 예제의 몇 %에 있어야 하는지**를 정하는 규칙. `presence.min_fraction`, `min_count`.

## 쉽게 말하면
출석부에서 "수업의 최소 80%는 출석"이라는 기준과 같다.

## 자세히
(TFDV 문서 직접 확인.)
```
feature {
  name: "payment_type"
  presence { min_fraction: 1.0 min_count: 1 }
}
```
- 필수 특징은 `min_fraction: 1.0`. 50% 이상이면 충분하게 바꾸려면:
```python
tfdv.get_feature(schema, 'payment_type').presence.min_fraction = 0.5
```
- 스키마는 어떤 특징이 있어야 하는지, 타입, 예제당 값의 개수, 존재 비율, 도메인을 기술한다.
- 규칙 위반은 `validate_statistics` 결과의 이상으로 나타난다.

## 그림으로 보기
```mermaid
flowchart LR
  F["특징"] --> P{"존재율 >= min_fraction?"}
  P -->|예| OK["정상"]
  P -->|아니오| AN["이상 보고"]
```

## 예시
`user_id`는 항상 있어야 하므로 1.0, 선택 입력 `coupon`은 0.1.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| presence | 얼마나 자주 존재 |
| [value_count](#value-count-constraint) | 존재할 때 값이 몇 개 |

## 더 읽을거리
- [TFDV: Get started](https://www.tensorflow.org/tfx/data_validation/get_started) — 직접 읽음.
