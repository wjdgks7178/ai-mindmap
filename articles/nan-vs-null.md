# NaN vs null

> **NaN은 부동소수점의 특수 값**이고 null은 "값 없음"을 뜻하는 별도 개념이다. 데이터 검증에서는 둘을 따로 세야 한다.

## 쉽게 말하면
시험 점수표에서 "0점"과 "채점 불가(?)"와 "결시(빈칸)"는 모두 다르다. NaN은 "계산이 성립하지 않는 결과", null은 "기록 자체가 없음"에 가깝다.

## 자세히
(Wikipedia NaN과 pandas 공식 문서를 직접 읽었다.)
- NaN은 IEEE 754의 특수 부동소수점 값이다. 0/0, ∞−∞, 음수의 제곱근 같은 **불확정·복소 결과**로 생기고, 결측을 나타내는 용도로도 쓰이지만 문서는 이를 null 참조가 아닌 특수 값으로 설명한다.
- pandas의 결측 표시는 dtype마다 다르다: float64는 `np.nan`, 날짜·시간은 `NaT`, 널 허용 dtype(`Int64`, `string` 등)은 `pd.NA`, object는 `None`·`np.nan`·`pd.NA`.
- `pd.isna()`는 `np.nan`, `None`, `NaT`, `pd.NA`를 모두 결측으로 본다.
- 정수 NumPy dtype에 결측이 생기면 float64로 승격되지만 널 허용 dtype은 타입이 유지된다.
- 검증 규칙: NaN 비율과 null 비율을 구분해 보고하고, 계산 오류(NaN)와 입력 누락(null)을 원인별로 추적한다(일반 원칙).

## 그림으로 보기
```mermaid
flowchart TD
  A["값 없음"] --> N["null / pd.NA / None: 기록 없음"]
  B["계산 불가"] --> M["NaN: 0/0, inf-inf, sqrt(-1)"]
```

## 예시
```python
import pandas as pd, numpy as np
pd.isna(pd.Series([1.0, np.nan, None]))   # False True True
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| NaN | 계산 결과 특수 값(부동소수점) |
| null / NA | 값 없음(결측) |
| 0 | 실제 값 0 |

## 더 읽을거리
- [Wikipedia: NaN](https://en.wikipedia.org/wiki/NaN) — 직접 읽음.
- [pandas: Working with missing data](https://pandas.pydata.org/docs/user_guide/missing_data.html) — 직접 읽음.
