# GX 예상 밖 비율

> Great Expectations(GX)의 검증 결과에는 비율이 **세 가지** 나온다: `unexpected_percent`, `unexpected_percent_nonmissing`, `unexpected_percent_total`. 분자는 같고(예상 밖 값의 수) **분모가 다르다**. 어느 비율로 `mostly`를 판단하는지 알고 읽지 않으면 숫자를 오해하기 쉽다.

## 쉽게 말하면
설문 1,000명 중 500명이 답을 비웠고 300명이 이상한 답을 냈다고 하자. "이상한 답 비율"은 전체 1,000명 기준이면 30%, 답을 한 500명 기준이면 60%다. 어느 분모로 말하느냐에 따라 같은 사실이 30%도 되고 60%도 된다.

## 자세히
GX 0.18 문서의 result_format 페이지와 GitHub 이슈 #10778(유지보수자 답변)을 직접 읽었다. 정의는 문서의 SUMMARY 항목 기준이다.
- **기본 필드**
  - `element_count`: 컬럼의 전체 값 수
  - `missing_count`, `missing_percent`: 결측 값 수와 비율
  - `unexpected_count`: 예상 밖 값 수
  - `unexpected_percent`: "전체 예상 밖 비율"
  - `unexpected_percent_nonmissing`: **결측을 분모에서 뺀** 예상 밖 비율
  - `partial_unexpected_list`: 위반 값 최대 20개
  - 이 필드들은 `BOOLEAN_ONLY`에서는 나오지 않고 `BASIC`·`SUMMARY`·`COMPLETE`에서 나온다.
- **`unexpected_percent_total`**: 문서 표에는 정의가 없고 예시 출력에만 나타난다. 이슈 #10778의 유지보수자 답변(2025-01-21)이 계산을 설명한다: **unexpected_count ÷ element_count**. element_count에 결측 행이 이미 포함되므로 missing_count를 더하면 이중 계산이라고 한다.
- **문서 예시(BASIC)**: `expect_column_values_to_be_in_set`, 값 8개 중 5개 위반, 결측 0 → `unexpected_percent` 62.5, `unexpected_percent_total` 62.5, `unexpected_percent_nonmissing` 62.5(결측이 없어 모두 같음).
- **이슈의 실제 숫자(결측이 많은 경우)**: element_count 921,750 / unexpected_count 211,608 / missing_count 600,924.
  - `unexpected_percent_nonmissing` = 211,608 ÷ (921,750 − 600,924 = 320,826) ≈ **65.96%**
  - `unexpected_percent_total` = 211,608 ÷ 921,750 ≈ **22.95%**
  - 이슈 보고자는 둘이 다르다고 문제 삼았지만 유지보수자는 "계산은 올바르며 분모를 잘못 이해한 것"이라고 답했고 이슈는 종료됐다.
  - 이슈에 나온 `unexpected_percent`(65.957%)는 이 예에서 nonmissing 값과 같다(결측을 제외한 행 기준으로 보인다). 이는 예시 숫자에서 읽은 것이며 필드 정의 문구는 "전체 예상 밖 비율"이라 헷갈리기 쉽다.
- **`mostly`와의 관계(제안)**: `mostly`는 기대가 통과하는 최소 합격 비율(0~1)이다. 어느 분모 기준인지에 따라 같은 데이터가 통과도 실패도 될 수 있으므로, 결측을 어떻게 취급할지(허용·위반)를 먼저 정하고 그에 맞는 필드를 본다([GX mostly 파라미터](#gx-mostly)). 결측이 많은 컬럼은 `nonmissing`만 보면 위반 규모를 과대평가하고, `total`만 보면 결측 문제를 가린다. 두 값과 `missing_percent`를 함께 읽는 편이 안전하다.
- **주의**: 버전에 따라 필드 구성이 다를 수 있다(GX 1.x와 0.18). 현재 버전의 결과 객체를 직접 출력해 확인한다.

## 그림으로 보기
```mermaid
flowchart TD
  E["element_count = 921,750"] --> T["unexpected_percent_total = 211,608 ÷ 921,750 = 22.95%"]
  M["missing_count = 600,924"] --> NM["분모 = 921,750 − 600,924 = 320,826"]
  U["unexpected_count = 211,608"] --> T
  U --> N["unexpected_percent_nonmissing = 211,608 ÷ 320,826 = 65.96%"]
  NM --> N
```
```mermaid
flowchart LR
  A["결측을 위반으로 볼까?"] -->|"결측은 별도 문제"| B["nonmissing 기준 + missing_percent 별도 감시"]
  A -->|"결측도 포함해 전체 기준"| C["total 기준"]
```

## 예시
```python
res = validator.expect_column_values_to_be_in_set("grade", ["A","B"], result_format="BASIC")
r = res.result
print(r["element_count"], r["missing_count"], r["unexpected_count"])
print(r["unexpected_percent"], r["unexpected_percent_nonmissing"], r["unexpected_percent_total"])
```
- 교육 활용: 행 10개(결측 4, 위반 3, 정상 3)로 세 비율을 손으로 계산해 30%, 50%, 30% 같은 값이 어떻게 나오는지 맞춰 본다(`unexpected_percent`의 정의는 버전별 결과로 확인).

## 헷갈리는 것과 비교
| 필드 | 분모 |
|---|---|
| `unexpected_percent_total` | `element_count`(전체 행, 결측 포함) |
| `unexpected_percent_nonmissing` | `element_count − missing_count`(결측 제외) |
| `missing_percent` | `element_count` 대비 결측 비율 |
| [GX mostly](#gx-mostly) | 합격 최소 비율 임계값 |

## 더 읽을거리
- [Result format (GX 0.18 문서)](https://docs.greatexpectations.io/docs/0.18/reference/learn/expectations/result_format/) — 필드 정의와 BASIC 예시(직접 읽음).
- [GX 이슈 #10778](https://github.com/great-expectations/great_expectations/issues/10778) — 세 비율 계산 설명(직접 읽음).
