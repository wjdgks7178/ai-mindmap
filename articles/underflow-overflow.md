# 언더플로와 오버플로

> 계산 결과가 숫자 형식이 표현할 수 있는 **범위를 벗어난** 상태. 너무 커서 넘치면 오버플로, 0에 너무 가까워 최소 정상 수보다 작아지면 언더플로다.

## 쉽게 말하면
계산기 화면이 8자리뿐이면 99,999,999에 1을 더할 수 없다(오버플로). 반대로 0.00000001보다 작은 수는 표시할 자리가 없어 0으로 보인다(언더플로). 둘 다 "정밀도"가 아니라 "범위"의 문제다.

## 자세히
- **언더플로**: 결과가 최소 정상 수(fminN)보다 0에 가깝다. 지수가 −128~127인 형식에서 지수 −128 미만이 필요하면 발생(Wikipedia). 옛 설계는 0으로 바꿨고(flush to zero), IEEE 754(1984)는 **비정규 수(subnormal)**로 간격을 메워 점진적으로 0에 접근하게 한다.
- **정수 오버플로**: 보통 2^W로 나눈 나머지로 되돌아간다(8비트에서 255+2=1). GPU·DSP는 포화(최댓값에 고정)하기도 한다. 사례: 1996 Ariane 5 비행 실패, 2015 보잉 787의 32비트 카운터가 약 249일 후 넘친 문제.
- **부동소수점 오버플로**: IEEE 754 규칙상 표현 한계를 넘으면 ±inf가 된다(위 Wikipedia 페이지엔 없는 내용이며 아래 실행으로 확인).
- **범위(직접 확인)**: float32 최댓값 3.4e38, 최소 정상 수 1.18e-38, 최소 비정규 수 1e-45 / float16 최댓값 6.55e4. float16은 범위가 좁아 오버플로가 흔하다.
- **AI에서의 대표 사고**: ① softmax의 exp(1000)=inf → inf/inf=NaN. 최댓값을 빼는 [log-sum-exp 트릭](#log-sum-exp-trick)으로 해결 ② 확률을 여러 번 곱하면 언더플로 → 로그 확률로 합산 ③ fp16 기울기 소실 → [손실 스케일링](#mixed-precision-loss-scaling).
- [기계 엡실론](#machine-epsilon)은 "얼마나 촘촘한가", 범위는 "얼마나 큰/작은 수까지 되는가"로 별개 축이다.

## 그림으로 보기
```mermaid
flowchart LR
    U["언더플로<br/>→ 0 근처"] --- N["정상 범위"] --- O["오버플로<br/>→ inf"]
```

```mermaid
flowchart TD
    X["softmax(1000, 1001)"] --> E["exp 계산"]
    E -->|"그대로"| I["inf / inf = NaN"]
    X --> M["최댓값 빼기"] --> S["안정적인 확률"]
```

## 예시
```python
import numpy as np
np.exp(np.float32(100))    # inf (float32 최댓값 3.4e38 초과)
np.exp(np.float32(-110))   # 0.0 (언더플로)
x = np.array([1000., 1001.])
np.exp(x) / np.exp(x).sum()          # [nan nan]
e = np.exp(x - x.max()); e / e.sum() # [0.269 0.731]
```
- 교육 포인트: 손실이 갑자기 NaN이 될 때 확인할 첫 번째 가설.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 오버플로 | 값이 너무 큼 → inf(정수는 되감김) |
| 언더플로 | 값이 너무 작음 → 0 또는 비정규 수 |
| [상쇄 오차](#catastrophic-cancellation) | 범위 안이지만 자릿수가 소실 |
| 기울기 폭발·소실 | 깊은 망에서 기울기가 커지거나 작아지는 학습 현상(원인은 다르나 수치 오버·언더플로로 드러남) |

## 더 읽을거리
- [Arithmetic underflow (Wikipedia)](https://en.wikipedia.org/wiki/Arithmetic_underflow) — 비정규 수와 flush to zero.
- [Integer overflow (Wikipedia)](https://en.wikipedia.org/wiki/Integer_overflow) — 되감김, 포화, 사고 사례.
