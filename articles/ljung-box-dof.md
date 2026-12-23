# Ljung-Box 자유도 (모수 수 보정)

> 적합된 ARMA 모형의 잔차에 Ljung-Box 검정을 쓸 때는 χ² 분포의 자유도를 **시차 수 ℓ에서 추정한 ARMA 모수 개수(p+q)를 뺀 값**으로 쓴다. 이 보정을 빼면 검정이 너무 보수적이 되어 잔차에 남은 구조를 놓치기 쉽다.

## 쉽게 말하면
시험 점수를 설명하는 공식 두 개(모수 2개)를 학생 데이터에서 직접 뽑아 만들었다면, 그 공식이 데이터에 이미 맞춰진 만큼 "남은 자유로움"이 줄어든다. 검정에서도 그만큼 자유도를 깎아야 공정하다.

## 자세히
(statsmodels `acorr_ljungbox`의 `model_df`와 FPP2 5.4절의 "ARIMA에서는 자유도를 조정한다"는 서술을 확인; 수치는 직접 실행)
- **원리**: 순수 백색잡음 데이터에서는 Q*가 자유도 ℓ의 χ² 분포. 그러나 ARMA 모수를 데이터로 추정하면 잔차 자기상관이 그만큼 작게 눌려, 자유도를 **ℓ − (p+q)**로 줄여야 한다. FPP2는 ARIMA의 경우 자유도를 조정한다고 말하며 R 코드의 `fitdf=K` 인자를 언급한다. statsmodels에서는 `model_df`에 p+q를 넣는다.
- **직접 계산 예(ARMA(1,1) 합성 200개, ℓ=8)**: 같은 Q* = 7.329에서 `model_df=0`(자유도 8)이면 p = **0.502**, `model_df=2`(자유도 6)이면 p = **0.292**. 5% 임계값은 자유도 8에서 15.51, 자유도 6에서 12.59로 낮아진다.
- **크기(size) 점검**: 참인 ARMA(1,1)을 적합하고 ℓ=10에서 5% 수준으로 검정한 기각 비율은 보정을 **무시하면 1.7%**, **p+q=2로 보정하면 4.3%**(반복 300번, T=200). 보정 없이는 **너무 적게 기각**(보수적)하고, 보정하면 명목 5%에 더 가깝다.
- **의미**: 보정 없는 검정은 모형 잔차에 남은 자기상관을 못 잡는 쪽으로 편향된다. 시차 수 ℓ가 작을수록 영향이 크다(ℓ=10에서 자유도 2 감소는 20%).
- **주의(해석)**: 상수항·분산은 보통 세지 않고 AR·MA 계수 수만 센다. ℓ는 모수 수보다 커야 한다(ℓ>p+q).

## 그림으로 보기
```mermaid
flowchart LR
    L["시차 수 ℓ"] --> D["χ² 자유도 = ℓ − (p+q)"]
    P["추정한 ARMA 모수 p+q"] --> D
    D --> C["임계값·p값"]
```
```mermaid
flowchart TD
    A["보정 무시"] --> B["너무 보수적: 구조를 놓침"]
    C["보정 적용"] --> E["명목 수준에 가까움"]
```

## 예시
```python
from statsmodels.stats.diagnostic import acorr_ljungbox
# ARMA(1,1) 적합 후 잔차 검정: model_df = p + q = 2
lb = acorr_ljungbox(result.resid, lags=[10], model_df=2, return_df=True)
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 자유도 ℓ | 원 시계열·백색잡음 검정 |
| 자유도 ℓ−(p+q) | 적합 모형 잔차 검정 |
| [포트맨토 검정](#portmanteau-test) | 상위 노드. 통계량 자체 |
| 모형 자유도 | 추정한 모수의 수(여기서는 p+q) |

## 더 읽을거리
- [FPP2 5.4 Residual diagnostics](https://otexts.com/fpp2/residuals.html) — 자유도 조정 언급(열어 확인).
- [statsmodels acorr_ljungbox](https://www.statsmodels.org/stable/generated/statsmodels.stats.diagnostic.acorr_ljungbox.html) — model_df 인자(검색 결과에서 이름 확인, 이 노드에서는 코드를 실행해 검증).
