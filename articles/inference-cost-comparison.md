# 추론 비용 비교

> 시계열 파운데이션 모델과 통계 모델을 **정확도뿐 아니라 예측 한 번에 드는 시간·메모리·비용**까지 함께 비교하는 관점.

## 쉽게 말하면
택시와 자전거를 비교할 때 속도만 보면 안 된다. 연료비, 주차, 짧은 거리에선 자전거가 더 싸다. 모델도 정확도 1% 향상이 비용 몇 배를 정당화하는지 따져야 한다.

## 자세히
- **통계 모델(ARIMA·ETS)**: 시리즈마다 따로 적합해 CPU로 빠르게 돌고 해석이 쉽다. 시리즈가 수만 개면 적합 횟수가 많아진다(해석).
- **파운데이션 모델**: 사전학습 모델 한 번 로드 후 여러 시리즈에 적용(재학습 불필요) — 하지만 파라미터가 크면 GPU·메모리가 든다. TimesFM은 약 200M 파라미터로 LLM보다 작다(Google 블로그).
- **같은 계열 안의 비용 차이**: Chronos-Bolt는 같은 크기의 원본 Chronos보다 최대 250배 빠르고 메모리 20배 효율(README 주장)이라 모델 설계가 비용을 크게 바꾼다([Chronos-Bolt](#chronos-bolt-patch)).
- **비교 체크리스트(해석)**: 시리즈 수·예측 주기, 지연 시간 요구, 하드웨어, 유지보수(재학습·모니터링), 확률 예측 필요 여부.
- 정확도 차이가 작으면 단순 모델이 운영 비용에서 이긴다.

## 그림으로 보기
```mermaid
flowchart LR
    A["정확도"] --> D["선택"]
    B["추론 시간·메모리"] --> D
    C["운영·유지 비용"] --> D
```
```mermaid
flowchart TD
    S["시리즈 수 많음 + 지연 허용"] --> F["파운데이션 배치 추론"]
    T["시리즈 적고 설명 필요"] --> M["ARIMA/ETS"]
```

## 예시
매일 밤 5만 개 상품 수요를 예측한다면, GPU 한 대에서 배치 추론하는 파운데이션 모델과 CPU 5만 번 적합 중 어느 쪽이 총비용이 낮은지 시험 운영으로 측정한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 추론 비용 | 예측 시점의 비용 |
| 학습 비용 | 사전학습·파인튜닝 비용(보통 모델 제공자 부담) |
| [제로샷](#zero-shot-forecasting-chronos) | 재학습 비용을 없앰 |

## 더 읽을거리
- [amazon-science/chronos-forecasting](https://github.com/amazon-science/chronos-forecasting) — Bolt의 속도·메모리 주장.
- [Google Research 블로그](https://research.google/blog/a-decoder-only-foundation-model-for-time-series-forecasting/) — 약 200M 파라미터.
