# TPU

> Google이 신경망 연산용으로 만든 전용 칩(ASIC, Tensor Processing Unit). 행렬 연산에 최적화한 시스톨릭 배열 구조를 쓴다.

## 쉽게 말하면
범용 공구 세트(CPU·GPU) 대신 "신경망 계산만 하는 전용 기계"를 만든 것이다. 쓰임이 좁은 대신 효율이 높다.

## 자세히
(Wikipedia 「Tensor Processing Unit」 기준)
- **역사**: Google이 2015년부터 내부 사용, 2016년 5월 공개, 2018년 Google Cloud로 외부 제공.
- **설계**: 초기 버전은 시스톨릭 배열 기반의 8비트 행렬 엔진. 이후 세대는 학습까지 위해 bfloat16을 지원.
- **세대**: v1(2015), v2(2017), v3(2018), v4(2021), v5e·v5p(2023), v6e "Trillium"(2024), v7 "Ironwood"(2025), v8t·v8i(2026년 4월 발표, 처음으로 학습·추론 설계 분리).
- **변종**: Edge TPU는 기기용 소형 저전력 칩(Coral 브랜드, Pixel 폰).
- **파트너**: Broadcom이 공동 개발, TSMC가 제조.
- 위치: GPU([텐서 코어](#tensor-core), [CUDA](#cuda))와 달리 Google Cloud를 통해 제공되는 전용 칩. 칩 선택은 [모델 호스팅 옵션](#model-hosting-options) 비교의 일부.
- 한계: 성능 비교 수치는 이 출처에 없으며 제조사 자료·독립 벤치마크 확인이 필요하다.

## 그림으로 보기
```mermaid
flowchart LR
    V1["v1 2015"] --> V2["v2 2017"] --> V4["v4 2021"] --> V6["v6e 2024"] --> V7["v7 2025"] --> V8["v8t·v8i 2026"]
```

```mermaid
flowchart TB
    CPU["CPU: 범용"] --> GPU["GPU: 병렬 범용"] --> TPU["TPU: 신경망 전용"]
```

## 예시
- 클라우드에서 모델 학습·추론 서비스를 고를 때 GPU 인스턴스와 TPU를 비교.
- 교육: 범용 도구와 전용 도구의 효율·유연성 트레이드오프 토론.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| TPU | Google의 신경망 전용 ASIC |
| GPU | 병렬 범용 연산, 그래픽 겸용 |
| NPU | 기기용 신경망 가속기의 일반 용어(휴대폰 등) |

## 더 읽을거리
- [Tensor Processing Unit (Wikipedia)](https://en.wikipedia.org/wiki/Tensor_Processing_Unit) — 세대·설계.
