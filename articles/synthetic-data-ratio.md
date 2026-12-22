# 합성 데이터 비율

> 사전학습 코퍼스에서 합성 데이터를 얼마나 섞을지의 문제. Chronos는 합성(KernelSynth)이 **약 10%일 때 가장 일관되게 좋았고** 비율이 더 높으면 성능이 나빠졌다고 보고했다.

## 쉽게 말하면
소금을 음식에 조금 치면 맛이 살지만 많이 넣으면 망친다. 합성 데이터도 실제 데이터를 보충하는 양념이지 주재료가 아니다.

## 자세히
(Chronos 논문 기준)
- **기본 혼합**: TSMixup 증강과 KernelSynth를 **9:1**로 샘플링.
- **절제 실험**: 합성 비율을 0%~100%로 바꿔 보았다. 논문 문장: "The most consistent improvement is observed around the 10% synthetic data proportion." 비율이 더 높을수록 성능이 나빠졌다.
- **해석**: 합성 데이터는 다양성을 주지만 현실 분포와 다르므로 많아지면 모델이 "합성 세계"에 적응한다(해석).
- **반례**: ForecastPFN은 합성 데이터만으로 학습해도 제로샷 예측을 한다고 주장한다([ForecastPFN](#forecastpfn)). 모델 구조·합성 분포 설계에 따라 다르다.
- 적용 시 자신의 데이터에서 비율을 0, 5, 10, 25%로 바꿔 검증 손실을 본다(해석).

## 그림으로 보기
```mermaid
flowchart LR
    R["실제+TSMixup 90%"] --> M["혼합"]
    S["KernelSynth 10%"] --> M
    M --> P["사전학습"]
```
```mermaid
flowchart TD
    A["합성 0%"] --> B["합성 10%: 최선에 가까움"] --> C["합성 100%: 나빠짐"]
```

## 예시
```python
batch = [sample_real() if np.random.rand() < 0.9 else sample_synth() for _ in range(256)]
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 합성 비율 | 코퍼스 구성 비율 |
| [TSMixup](#tsmixup) | 실제 데이터 증강 |
| [ForecastPFN](#forecastpfn) | 합성 100% 접근 |

## 더 읽을거리
- [Chronos (arXiv 2403.07815, HTML)](https://arxiv.org/html/2403.07815) — 합성 비율 절제 실험.
