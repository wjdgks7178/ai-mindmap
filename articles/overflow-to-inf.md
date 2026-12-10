# 오버플로와 Inf

> 부동소수점 계산 결과가 표현 범위를 넘으면 **무한대(Inf) 또는 가장 큰 유한 값**이 되고, 이는 불확정 결과인 NaN과는 다르다.

## 쉽게 말하면
계산기 화면이 넘칠 만큼 큰 수를 입력하면 "∞"가 뜨는 것과 같다. 계산이 불가능해서 "?"가 뜨는 것(NaN)과는 다른 사고다.

## 자세히
(Wikipedia NaN 직접 확인. IEEE 754의 0으로 나누기 규칙은 이 문서가 명시하지 않아 아래에 일반 지식으로 따로 표시한다.)
- 오버플로 결과는 무한대 또는 크기상 가장 큰 유한 값이며 NaN을 만드는 "invalid operation"과 구분된다.
- 일반 지식(출처 미확인): pandas는 기본적으로 `inf`를 결측으로 취급하지 않는다(`pd.isna(np.inf)`는 False). 무한대를 결측으로 보려면 `replace([np.inf,-np.inf], np.nan)` 후 `isna()`.
- 학습 데이터에서 Inf는 정규화·로그 변환 때 NaN으로 번져 모델을 망가뜨린다.
- 검증: 열별 Inf/−Inf 개수를 NaN과 함께 점검한다.

## 그림으로 보기
```mermaid
flowchart TD
  A["큰 값 곱셈"] --> O["오버플로 → Inf"]
  B["inf - inf"] --> N["NaN"]
```

## 예시
```python
s = pd.Series([1.0, np.inf, -np.inf, np.nan])
pd.isna(s.replace([np.inf, -np.inf], np.nan))
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| Inf | 범위 초과 |
| NaN | 계산 불가 |

## 더 읽을거리
- [Wikipedia: NaN](https://en.wikipedia.org/wiki/NaN) — 직접 읽음.
