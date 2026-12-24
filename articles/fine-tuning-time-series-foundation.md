# 시계열 파운데이션 파인튜닝

> 이미 사전학습된 시계열 모델을 **내 데이터로 조금 더 학습**시켜 맞추는 일. 제로샷보다 정확해질 수 있지만, 데이터가 적으면 득이 작거나 오히려 손해일 수 있다.

## 쉽게 말하면
다양한 가게를 두루 본 베테랑 점원(사전학습 모델)이 우리 가게에 와서 몇 주 일하며 손님 취향을 익히는 것이 파인튜닝이다. 가게 손님이 몇 명뿐이면 익힐 것이 없고, 너무 세게 익히면 그 몇 명의 버릇에만 맞춰진다(과적합).

## 자세히
(AutoGluon 공식 튜토리얼 "Forecasting with Chronos-2"를 열어 확인, 나머지는 검색 요약 기반이라 표시)
- **두 방식**: `full`(모든 가중치 갱신)과 `lora`(저랭크 어댑터만 학습). AutoGluon에서 Chronos-2를 `"fine_tune": True`로 켜면 **기본이 LoRA**로 메모리·디스크를 아낀다.
- **설정 예(공식 예시)**: `fine_tune_mode: "full"`, `fine_tune_lr: 1e-4`, `fine_tune_steps: 2000`, `fine_tune_batch_size: 32`. 학습률은 프레임워크마다 다르다(주장: chronos-forecasting 저장소 요약은 full 1e-6, LoRA 1e-5 권장이라고 하나 2차 요약이라 직접 확인 필요).
- **효과는 작을 수 있다(공식 예시 수치)**: 전력 부하 예제에서 테스트 점수가 제로샷 −0.6962 → 파인튜닝 −0.6875(높을수록 좋음, 소폭 개선), 검증 점수는 −0.8172 → −0.8242로 오히려 소폭 하락. 시간은 제로샷 1초 미만 vs 약 267초.
- **언제 하나**: 튜토리얼은 시계열이 **100개 이상**이고 이력 길이 중앙값이 예측 길이의 **3배 넘을 때** 권한다. 그렇지 않으면 제로샷과 파인튜닝을 섞는 `chronos2_ensemble` 프리셋을 쓰라고 한다.
- **Chronos-3**: 모델 카드에는 파인튜닝이 "coming soon"으로 표시되어 있다([Chronos-3](#chronos-3)).
- **판단 순서(해석)**: ① 제로샷 기준선 ② 공변량 추가 ③ 그래도 부족하면 LoRA ④ 데이터가 충분하면 full.

## 그림으로 보기
```mermaid
flowchart TD
    A["사전학습 모델"] --> B["제로샷 평가"]
    B --> C{"충분한가?"}
    C -- 예 --> D["그대로 사용"]
    C -- 아니오 --> E{"시계열 100개 이상?"}
    E -- 아니오 --> F["제로샷+튜닝 앙상블"]
    E -- 예 --> G["LoRA 파인튜닝"]
    G --> H["검증 점수 비교"]
```
```mermaid
flowchart LR
    W["원래 가중치 동결"] --> L["작은 LoRA 어댑터만 학습"]
    L --> O["원래+어댑터로 예측"]
```

## 예시
```python
predictor = TimeSeriesPredictor(prediction_length=24, target="load").fit(
    train_data,
    hyperparameters={"Chronos2": [
        {"ag_args": {"name_suffix": "ZeroShot"}},
        {"fine_tune": True, "ag_args": {"name_suffix": "FineTuned"}}]},
    time_limit=300)
```
제로샷과 파인튜닝 모델을 나란히 학습해 검증 점수로 고른다. 직접 실행하지는 못했다(공식 예시 인용).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 제로샷 | 학습 없이 바로 예측 |
| full 파인튜닝 | 모든 가중치 갱신, 자원·과적합 위험 큼 |
| LoRA | 작은 어댑터만 학습, 가벼움 |
| 처음부터 학습 | 사전학습 없이 내 데이터로만 |

## 더 읽을거리
- [Forecasting with Chronos-2 (AutoGluon)](https://auto.gluon.ai/dev/tutorials/timeseries/forecasting-chronos.html) — 파인튜닝 설정·결과·권장 조건.
- [amazon/chronos-3-base (Hugging Face)](https://huggingface.co/amazon/chronos-3-base) — 파인튜닝 지원 상태 표기.
