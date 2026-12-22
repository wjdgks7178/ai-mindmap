# 확률 예측 평가

> 평균 한 값이 아니라 **분위수·구간·전체 분포 예측**이 얼마나 정확하고 잘 보정됐는지 재는 방법. 분위수 점수(핀볼 손실), Winkler 점수, CRPS, 스킬 점수가 쓰인다.

## 쉽게 말하면
"내일 판매는 100개"보다 "80~120개일 가능성이 90%"가 쓸모가 있다. 이때 구간이 너무 넓으면 쓸모없고 너무 좁아 자주 빗나가면 위험하다. 확률 예측 평가는 그 균형을 점수로 만든다.

## 자세히
(FPP3 5.9 Evaluating distributional forecast accuracy 기준)
- **분위수 점수(핀볼 손실)**: 분위 p의 예측 f, 관측 y에 대해 y < f면 2(1−p)(f−y), 아니면 2p(y−f). p=0.5면 절대오차. p>0.5는 과대 예측보다 과소 예측을 더 크게 벌한다. 낮을수록 좋다.
- **Winkler 점수**: 구간 [ℓ, u]의 폭 + 관측이 밖이면 벗어난 만큼의 벌점(2/α 배). 좁고 잘 맞는 구간이 좋다.
- **CRPS**: 모든 p에 대한 분위수 점수의 평균. 전체 분포를 평가하며 낮을수록 좋다.
- **스킬 점수**: (CRPS_naive − CRPS_method) / CRPS_naive. 기준 모형(나이브)=0, 양수면 개선. 예: −0.266은 나이브보다 26.6% 나쁨. 스케일이 다른 시계열 비교에 유용.
- 파운데이션 모델은 분위수를 직접 내므로([Chronos-Bolt](#chronos-bolt-patch)) 이 지표들로 평가한다. [GIFT-Eval](#gift-eval-benchmark)류 벤치마크도 확률 지표를 쓴다(해석).

## 그림으로 보기
```mermaid
flowchart LR
    F["분위수 예측"] --> Q["분위수 점수"]
    Q --> C["여러 p 평균 = CRPS"]
    C --> S["스킬 점수: 나이브 대비"]
```
```mermaid
flowchart TD
    I["예측 구간"] --> W["Winkler: 폭 + 이탈 벌점"]
```

## 예시
```python
def pinball(y, f, p):
    return np.where(y < f, 2*(1-p)*(f-y), 2*p*(y-f))
```
90% 구간 [80, 120]에서 관측이 130이면 Winkler = 40 + (2/0.1)·10 = 240.

## 헷갈리는 것과 비교
| 개념 | 대상 |
|---|---|
| MAE·RMSE | 점 예측 |
| 분위수 점수 | 한 분위수 |
| Winkler | 예측 구간 |
| CRPS | 전체 분포 |

## 더 읽을거리
- [FPP3 5.9 Evaluating distributional forecast accuracy](https://otexts.com/fpp3/distaccuracy.html) — 식과 해석.
