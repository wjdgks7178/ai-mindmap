# CRPS

> 연속 순위 확률 점수(Continuous Ranked Probability Score). 예측 **분포 전체**가 관측값을 얼마나 잘 설명하는지 재는 점수로, 모든 분위수의 핀볼 손실을 평균한 것이다. 낮을수록 좋다.

## 쉽게 말하면
점 예측은 "100"이라는 한 발의 화살이고, 확률 예측은 화살이 퍼질 모양까지 예측하는 것이다. CRPS는 퍼진 모양 전체가 과녁(관측)에 얼마나 잘 모였는지 한 점수로 준다.

## 자세히
(FPP3 5.9 기준)
- 모든 분위수 p에 대한 [분위수 점수](#pinball-loss)를 평균한 값 = CRPS. 분포 전체에 대한 가중 절대오차와 비슷하다.
- 점 예측이면 MAE와 같아진다(분포가 한 점일 때, 해석).
- **스킬 점수**: (CRPS_나이브 − CRPS_방법)/CRPS_나이브로 기준 모형 대비 개선율을 낸다. 0=나이브 수준, 양수=개선, 음수=악화.
- 시계열 파운데이션 모델·확률 예측 벤치마크가 주요 지표로 쓴다([GIFT-Eval](#gift-eval-benchmark)류, 해석).
- 한계: 여러 시계열을 평균할 때 스케일이 큰 시리즈가 지배한다 → 스킬 점수나 스케일 정규화.

## 그림으로 보기
```mermaid
flowchart LR
    Q1["p=0.1 핀볼"] --> A["평균"]
    Q2["p=0.5 핀볼"] --> A
    Q3["p=0.9 핀볼"] --> A
    A --> C["CRPS"]
```
```mermaid
flowchart TD
    C["CRPS"] --> S["나이브 CRPS와 비교"] --> K["스킬 점수"]
```

## 예시
```python
ps = np.linspace(0.05, 0.95, 19)
crps_approx = np.mean([pinball(y, np.quantile(samples, p), p) for p in ps])
```

## 헷갈리는 것과 비교
| 개념 | 대상 |
|---|---|
| MAE | 점 예측 |
| [핀볼 손실](#pinball-loss) | 한 분위수 |
| [Winkler](#winkler-score) | 구간 |
| CRPS | 전체 분포 |

## 더 읽을거리
- [FPP3 5.9 Evaluating distributional forecast accuracy](https://otexts.com/fpp3/distaccuracy.html) — CRPS와 스킬 점수.
