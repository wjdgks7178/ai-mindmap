# 지수 알몬 가중치

> 고빈도 시차 j에 대한 가중치를 **exp(θ₁j + θ₂j²)를 정규화한 값**으로 정하는 함수. 모수 2개만으로 감소형·언덕형 등 다양한 모양의 시차 가중치를 만든다. MIDAS 회귀의 기본 선택지다.

## 쉽게 말하면
지난 22일 각각에 점수를 따로 매기는 대신 "최근 일수록 크고 천천히 줄어드는 곡선"을 숫자 두 개로 그려 그 곡선 높이를 가중치로 쓰는 것이다. 곡선이 그려지면 가중치 합이 1이 되도록 맞춘다.

## 자세히
Foroni·Marcellino·Schumacher의 *U-MIDAS*(Bundesbank DP 35/2011) 본문 PDF를 직접 읽었다.
- **식**: 원래 MIDAS는 y_t = β₀ + β₁ B(L; θ) x_{t−1} + ε_t. 여기서 B(L; θ) = Σ_{j=0..K} b(j; θ) Lʲ, b(j; θ) = exp(θ₁j + θ₂j²) / Σ_{j=0..K} exp(θ₁j + θ₂j²). 지수 알몬 시차는 Lütkepohl(1981) 형태로 소개된다.
- **장점**: 긴 시차를 **소수의 모수**로 표현할 수 있어 월별 y와 일별 x처럼 주기 차이가 큰 금융 응용에 유용하다.
- **단점(논문)**: ① 제약 1−B(L;θ)=…이 맞지 않을 수 있고 알몬 근사가 충분히 일반적이지 않을 수 있다. ② 충격 반응이 짧으면 몇 개의 시차만으로 충분해 선형 제한 없는 다항식이 낫다. ③ 모수에 대해 **크게 비선형**이라 OLS로 못 풀고 NLS가 필요하다.
- **모양의 직관**: θ₁=θ₂=0이면 모든 시차에 같은 가중치. θ₂가 음수이면 점점 줄어드는 모양(검색 요약·기존 노드 설명, 이번에 식을 직접 풀어 확인한 건 아님).
- **비교(논문의 결론)**: 분기·월처럼 주기 차이가 작으면 [제한 없는 MIDAS](#unrestricted-midas)가 대체로 더 낫고, 주기 차이가 클수록 시차 함수가 더 낫다. 몬테카를로는 제한 모형에 유리하게 설계됐으니 주의.
- **관련**: [MIDAS 회귀](#midas-regression)의 가중치 함수 중 하나.

## 그림으로 보기
```mermaid
flowchart LR
  T["θ₁, θ₂<br/>모수 2개"] --> E["exp(θ₁j + θ₂j²)"]
  E --> N["합이 1이 되게 정규화"]
  N --> W["시차별 가중치 b(j;θ)"]
  W --> R["MIDAS 회귀 설명변수"]
```

```mermaid
flowchart TB
  A["θ₁=θ₂=0"] --> A1["모든 시차 같은 가중"]
  B["θ₂ < 0"] --> B1["시차가 멀수록 감소"]
```

## 예시
```python
import numpy as np
def exp_almon(K, th1, th2):
    j = np.arange(K + 1)
    w = np.exp(th1 * j + th2 * j**2)
    return w / w.sum()
print(exp_almon(22, -0.05, -0.001).round(3))   # 22시차 가중치 곡선
```
(식을 옮긴 예시이며 θ 값은 임의다.)

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 지수 알몬 | 모수 2개, NLS |
| 제한 없는 MIDAS | 시차마다 계수, OLS |
| 베타 가중치 | 다른 모양 함수, 역시 소수 모수 |
| [MIDAS 회귀](#midas-regression) | 상위 개념 |

## 더 읽을거리
- [U-MIDAS: MIDAS regressions with unrestricted lag polynomials](https://www.bundesbank.de/resource/blob/703636/67ebc41ad0284bfe43aa7b6cd2c000f6/mL/2011-12-30-dkp-35-data.pdf) — PDF 직접 읽음.
- [MIDAS vs Lag-Llama for inflation nowcasting](https://arxiv.org/pdf/2407.08510) — 일부 직접 읽음(알몬·베타 소개 문단).
