# 이동 창 Z-점수

> 전체 평균·표준편차 대신 **최근 W개 구간의 평균·표준편차**로 Z-점수를 계산해, 수준이 천천히 변하는 시계열에서도 이상을 찾는 방법.

## 쉽게 말하면
여름과 겨울의 평균 기온은 다르다. 전 해 평균과 비교하면 여름 내내 "이상"이 뜬다. 지난 한 달과 비교하면 "이번 주만 유난히 덥다"를 알 수 있다. 비교 기준을 계속 갱신하는 것이다.

## 자세히
- **식**: z_t = (x_t − μ_W) / σ_W, μ_W·σ_W는 직전 W개의 평균·표준편차.
- **구현(pandas `rolling`)**: `window`는 개수 또는 시간 간격(`'7D'`), 기본은 오른쪽 끝 라벨(`center=False`)이라 **미래를 보지 않는다**. 정수 창에선 처음 `window−1`개가 NaN이고 `min_periods`로 줄일 수 있다.
- **현재 점을 창에 포함하면** 이상치가 기준을 끌어올려 점수가 작아진다. 직전 값까지만 쓰려면 `shift(1)` 후 계산하거나 `closed='left'` 계열을 쓴다(해석).
- **장점**: 추세·수준 변화에 적응. **약점**: 이상이 길게 이어지면 창이 오염돼 [마스킹](#masking-effect-outliers)이 생기고, 계절성이 있으면 오탐이 난다. 평균·표준편차 대신 [중앙값·MAD](#modified-z-score-mad)로 바꾸면 견고해진다.
- 창 크기 W: 작으면 민감하지만 불안정, 크면 느리게 적응.

## 그림으로 보기
```mermaid
flowchart LR
    X["시점 t 값"] --> Z["(x − 창 평균)/창 표준편차"]
    W["직전 W개"] --> Z
    Z --> T{"|z| > 3 ?"}
    T -->|"예"| A["이상 알림"]
```
```mermaid
flowchart TD
    A["전체 Z-점수: 수준 변화에 오탐"] --> B["이동 창: 기준이 따라감"]
```

## 예시
```python
r = s.shift(1).rolling(48, min_periods=24)
z = (s - r.mean()) / r.std()
anom = s[z.abs() > 3]
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 전체 Z-점수 | 전 기간 기준 |
| 이동 창 Z-점수 | 최근 구간 기준 |
| [수정 Z-점수](#modified-z-score-mad) | 견고한 통계로 대체 |

## 더 읽을거리
- [pandas DataFrame.rolling](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.rolling.html) — window·min_periods·center·closed.
- [NIST Handbook Detection of Outliers](https://www.itl.nist.gov/div898/handbook/eda/section3/eda35h.htm) — Z-점수의 한계.
