# shift 후 이동 창 계산

> 이동 창으로 평균·표준편차를 구할 때 **현재 점이 창 안에 들어가면** 이상값이 자기 자신의 기준을 끌어올려 점수가 작아진다. `shift(1)`을 먼저 걸거나 `closed='left'`로 창을 정하면 현재 점은 빠지고 직전 W개와만 비교한다.

## 쉽게 말하면
시험에서 내 점수를 반 평균과 비교하는데, 반 평균에 **내 점수가 이미 들어 있으면** 내가 만점을 받아도 평균이 같이 올라가 덜 튀어 보인다. 공정한 비교는 "나를 뺀 나머지 반"과 비교하는 것이다. 이동 창에서 현재 점을 빼는 일이 그것이다.

## 자세히
(pandas `DataFrame.rolling` 공식 문서를 열어 확인, 수치는 pandas 3.0.5에서 직접 실행)
- **기본 동작**: 정수 창 `rolling(2)`는 현재 행을 **포함**한다(행 2의 합 = 행1+행2). `center=False`가 기본이라 창은 오른쪽 끝 라벨, 미래는 보지 않는다.
- **`closed` 인자**: `'right'`(기본) = (처음, 끝]이라 현재 포함, `'left'` = [처음, 끝)이라 **현재 제외**, `'both'`·`'neither'`도 있다.
- **shift 방식**: `s.shift(1).rolling(W)`로 시리즈를 한 칸 밀면 각 시점은 직전 W개만 본다. pandas 문서에는 shift 예시가 없고 이 방식은 직접 확인한 변형이다. `rolling(W).mean().shift(1)`처럼 결과를 밀어도 같은 직전 W개 창이 되므로, 하나를 정해 일관되게 쓴다.
- **직접 실험**: N(100,2) 60개, 40번째 값만 130으로 바꾸고 W=20. 현재 점을 **포함**한 이동 Z는 **4.15**, 현재 점을 **제외**(shift(1))한 Z는 **20.91**이었다. `closed='left'`도 20.91로 같았다. 포함 방식은 이상값이 기준을 키워 점수를 5분의 1로 깎았다. 이 크기에선 둘 다 임계 3을 넘어 탐지됐지만, 이상이 작으면 포함 방식은 놓친다(해석).
- **왜 실시간 탐지에 중요한가(해석)**: 실제 운영에서는 "지금 들어온 값이 직전 기준과 얼마나 다른가"를 물으므로 현재 제외가 맞다. 현재를 포함하면 사후 분석에선 괜찮아도 경보 임계값이 실서비스와 어긋난다.
- **이어 쓰기**: 이상이 길게 이어지면 창이 오염되므로([마스킹](#masking-effect-outliers)) 중앙값·MAD 같은 견고 지표로 바꾸는 것을 검토한다([수정 Z-점수와 MAD](#modified-z-score-mad)).

## 그림으로 보기
```mermaid
flowchart LR
    A["현재 점 x_t"] --> C["창에 포함: 기준이 끌려 올라감"]
    A --> D["창에서 제외: 직전 W개와 비교"]
    C --> E["Z 작아짐 4.15"]
    D --> F["Z 큼 20.91"]
```
```mermaid
flowchart TD
    S["원본 시리즈"] --> SH["shift(1)"]
    SH --> R["rolling(W) 평균·표준편차"]
    R --> Z["z = (x − 평균)/표준편차"]
```

## 예시
```python
import numpy as np, pandas as pd
s = pd.Series(np.random.default_rng(0).normal(100, 2, 60)); s[40] = 130
W = 20
inc = (s - s.rolling(W).mean()) / s.rolling(W).std()                 # 현재 포함
mu, sd = s.shift(1).rolling(W).mean(), s.shift(1).rolling(W).std()
exc = (s - mu) / sd                                                   # 현재 제외
print(inc[40], exc[40])   # 약 4.15, 20.91
```
직접 실행한 값이다. `s.rolling(W, closed="left")`로도 같은 결과를 얻는다.

## 헷갈리는 것과 비교
| 방식 | 현재 점 | 특징 |
|---|---|---|
| `rolling(W)` 기본 | 포함 | 이상값이 기준을 끌어올림 |
| `shift(1).rolling(W)` | 제외 | 실시간 탐지에 적합 |
| `closed='left'` | 제외 | shift와 같은 결과(위 실험) |
| `center=True` | 앞뒤 포함 | 미래를 보므로 실시간 불가 |

## 더 읽을거리
- [pandas DataFrame.rolling](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.rolling.html) — window·min_periods·center·closed 설명(본문 확인).
