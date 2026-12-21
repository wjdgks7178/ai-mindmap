# stretch_tsibble 함수

> R의 tsibble 패키지가 주는 함수로, 시계열을 "처음 몇 개 → 하나씩 늘린 훈련 세트들"로 복제해 시계열 교차검증(롤링 원점)용 데이터를 한 번에 만들어 준다. `.init`은 시작 훈련 길이, `.step`은 한 번에 늘리는 개수다.

## 쉽게 말하면
교과서 앞부분 3쪽, 4쪽, 5쪽, … 식으로 "한 쪽씩 더 읽은 버전"을 책 전체 쪽수만큼 복사해 쌓아 두는 도구다. 각 복사본으로 모델을 학습하고 바로 다음 시점을 예측하면 롤링 원점 평가가 된다.

## 자세히
(FPP3 "Evaluating point forecast accuracy" 코드 기준)
- 사용법: 
  ```r
  google_2015_tr <- google_2015 |>
    stretch_tsibble(.init = 3, .step = 1) |>
    relocate(Date, Symbol, .id)
  ```
  `.init = 3`: 첫 훈련 세트는 관측 3개. `.step = 1`: 이후 훈련 세트가 하나씩 늘어난다. 새 키 `.id`가 각 훈련 세트를 구분한다.
- 문서의 결과는 31,875행·250개 `.id` 키. **직접 확인**: 구글 2015년 주가 데이터가 252거래일이라면, 훈련 세트는 길이 3부터 252까지의 250개이고 행의 합은 3+4+…+252 = 31,875로 일치한다.
- 이어서: `model(RW(Close ~ drift())) |> forecast(h = 1) |> accuracy(google_2015)`로 시계열 교차검증(TSCV) 정확도를 계산한다.
- **책의 결과(표류 방법, 구글 주가)**: 

  | 방법 | RMSE | MAE | MAPE | MASE |
  |---|---|---|---|---|
  | 교차검증 | 11.27 | 7.26 | 1.19 | 1.02 |
  | 훈련 세트 | 11.15 | 7.16 | 1.18 | 1.00 |

  훈련 세트 정확도가 모든 지표에서 조금 낮은(좋은) 것은 전체 데이터로 학습한 모델에서 나온 "예측"이기 때문이다. 책은 시계열 교차검증 RMSE가 가장 작은 모델을 고르라고 권한다([교차검증 RMSE vs 훈련 RMSE](#cv-vs-training-rmse)).
- 비용: 훈련 세트가 250개 복제되어 모델을 250번 적합한다. 데이터가 크면 `.step`을 키우거나 `.init`을 크게 한다.
- 파이썬 대응(해석): scikit-learn의 `TimeSeriesSplit`(확장 창)이 비슷한 역할이다([TimeSeriesSplit](#timeseriessplit-sklearn)).

## 그림으로 보기
```mermaid
flowchart LR
    S["시계열 252개"] --> T1["id1: 3개"]
    S --> T2["id2: 4개"]
    S --> T3["id250: 252개"]
    T1 --> F["각각 모델 적합·1단계 예측"]
    T2 --> F
    T3 --> F
    F --> A["오차 평균 = TSCV 정확도"]
```
```mermaid
flowchart TD
    P[".init 시작 길이"] --> X["첫 훈련 세트 크기"]
    Q[".step 증가량"] --> Y["훈련 세트 개수 감소·속도 향상"]
```

## 예시
일별 매출 2년(730개)에서 `.init = 365`, `.step = 7`로 1년치 이후부터 일주일 간격으로 원점을 옮겨 가며 28일 예측(`forecast(h = 28)`)의 MASE를 모델 간에 비교한다.

## 헷갈리는 것과 비교
| 도구 | 설명 |
|---|---|
| `stretch_tsibble()` | 확장 창 훈련 세트 만들기 |
| `slide_tsibble()` | 고정 길이 창(슬라이딩) 세트 |
| [롤링 원점 평가](#rolling-origin-evaluation) | 개념 |
| `TimeSeriesSplit` | 파이썬 확장 창 분할기 |

## 더 읽을거리
- [FPP3: Evaluating point forecast accuracy](https://otexts.com/fpp3/accuracy.html) — stretch_tsibble 코드와 TSCV vs 훈련 비교표.
