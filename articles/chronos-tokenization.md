# Chronos의 값 토큰화

> 시계열 숫자를 스케일링하고 구간별로 양자화해 "어휘 속 토큰"으로 바꾼 뒤, 언어 모델(T5)을 그대로 학습시키는 방법. 숫자 예측을 "다음 토큰 맞히기"로 다룬다.

## 쉽게 말하면
기온 20.3도를 "스무 몇 도 구간의 3번 칸"이라는 단어로 적어 두는 것이다. 모든 시계열을 같은 단어장(어휘)으로 번역하면, 글을 학습한 언어 모델 구조로 시계열도 "다음 단어 예측"처럼 배우고, 여러 번 뽑아 미래를 확률적으로 그려 낼 수 있다.

## 자세히
(arXiv 2403.07815 초록, amazon-science/chronos-forecasting README 기준)
- **핵심 아이디어**: 시계열 값을 **스케일링**(시계열마다 크기를 맞춤)하고 **양자화**(연속 값을 고정된 수의 구간으로 나눔)해 고정 어휘의 토큰열로 변환. 기존 트랜스포머 언어 모델 구조를 **교차 엔트로피 손실**로 학습한다.
- **모델**: 원래 Chronos는 T5 계열(tiny 8M, mini 20M, small 46M, base 200M, large 710M — README의 표기, 논문 초록은 20M~710M으로 요약). 공개 데이터와 가우시안 프로세스로 만든 **합성 데이터**로 사전학습해 일반화를 높였다.
- **예측**: 확률적. 여러 미래 궤적을 샘플링해 구간과 분위수를 얻는다.
- **성능(논문 초록)**: 42개 데이터셋 벤치마크에서 학습 코퍼스에 있는 데이터셋은 크게 앞섰고, **새 데이터셋에서는 제로샷으로** 해당 데이터로 학습한 방법과 비슷하거나 때로는 더 나았다.
- **후속 모델(README 기준, 확인일 2026-12-20)**: **Chronos-Bolt**(2024-11-26)는 패치 기반으로 컨텍스트를 패치 단위로 인코딩하고 디코더가 여러 미래 스텝의 분위수를 한 번에 출력(직접 다단계). 같은 크기의 원래 Chronos보다 최대 250배 빠르고 메모리 20배 효율이라고 서술한다. **Chronos-2**(2025-10-20), **Chronos-3**(README 기재 2026-12-06, 5가지 크기 25M~1.5B, 최대 32K 컨텍스트, 103개 분위수)가 나왔고 README는 토큰화 세부를 원래 Chronos에만 서술한다.
- **한계(해석)**: 양자화 해상도·스케일링 방식이 정밀도의 상한을 정한다. 같은 모델을 [랜덤 워크·계절 나이브](#random-walk-forecast) 같은 기준선, [MASE](#mase-scaled-error)와 비교해 도입 여부를 판단한다([기준선 먼저 원칙](#benchmark-first-principle)).

## 그림으로 보기
```mermaid
flowchart LR
    A["원 시계열 값"] --> B["시계열별 스케일링"]
    B --> C["구간 양자화 → 토큰 ID"]
    C --> D["T5 언어 모델: 다음 토큰 예측"]
    D --> E["여러 궤적 샘플링 → 역변환"]
    E --> F["확률적 예측: 분위수"]
```
```mermaid
flowchart TD
    O["Chronos: 토큰 하나씩 생성"] --> B["Bolt: 패치 입력, 여러 스텝 분위수 한 번에"]
    B --> N["Chronos-2·3: 더 큰 컨텍스트와 분위수"]
```

## 예시
```python
pipeline = Chronos3Pipeline.from_pretrained("amazon/chronos-3-base", device_map="cuda")
pred_df = pipeline.predict_df(context_df, prediction_length=24,
                              quantile_levels=[0.1, 0.5, 0.9],
                              id_column="id", timestamp_column="timestamp", target="target")
```
(README의 호출 형태를 줄인 것.) 24시간 앞 전력 수요를 분위수(10/50/90%)로 예측하고 계절 나이브와 비교한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| Chronos 토큰화 | 값을 스케일·양자화해 어휘 토큰으로 |
| 패치 방식(Bolt 등) | 여러 관측을 묶어 입력 |
| ARIMA | 시계열별로 학습하는 통계 모델 ([링크](#arima-order-selection)) |
| LLM 숫자 직접 생성 | 숫자를 텍스트로 쓰게 함 |

## 더 읽을거리
- [Chronos: Learning the Language of Time Series (arXiv 2403.07815)](https://arxiv.org/abs/2403.07815) — 토큰화와 제로샷 결과(초록).
- [amazon-science/chronos-forecasting](https://github.com/amazon-science/chronos-forecasting) — 모델 크기, Bolt, 사용법(README, 2026-12-20 확인).
