# NPU (신경망 처리 장치)

> 신경망의 행렬 곱셈을 낮은 정밀도(INT8·INT4·FP16 등)로 아주 효율적으로 처리하도록 만든 전용 연산 장치. 휴대폰·노트북 칩 안에 들어 있어 온디바이스 AI를 적은 전력으로 돌린다.

## 쉽게 말하면
CPU는 만능 요리사, GPU는 같은 일을 수백 명이 동시에 하는 대형 주방이라면, NPU는 "만두 빚기" 한 가지만 전용 기계로 하는 코너다. 범용성은 포기하고 한 가지 일을 전기를 아껴 가며 빠르게 한다.

## 자세히
(출처: Wikipedia "Neural processing unit" 열람 2026-12-31.)
- **정의**: 인공 신경망·컴퓨터 비전 등 AI 작업을 가속하는 전용 하드웨어. 독립 칩일 수도 있고 CPU·GPU 칩 안의 일부일 수도 있다.
- **설계 경향**: 많은 코어를 격자로 배치한 구조(manycore·spatial), 낮은 정밀도 연산, [데이터플로 구조](#dataflow-architecture), 메모리 안 연산 같은 방식이 쓰인다. 소비자용 NPU는 작고 전력 효율이 높게, 작은 모델을 적당한 속도로 돌리는 것이 목적이다.
- **정밀도**: INT4, INT8, FP8, FP16 같은 낮은 비트 형식을 지원한다. 그래서 모델을 NPU에 올리기 전에 [양자화](#quantization)가 필요한 경우가 많다.
- **TOPS**: "초당 조 번 연산"의 단위로 NPU 성능을 말할 때 흔히 쓴다. 연산 종류를 지정하지 않으며 보통 INT8 덧셈·곱셈을 센다. 칩끼리 TOPS를 비교할 때는 어떤 정밀도 기준인지 확인해야 한다(위 설명 기준).
- **예**: Apple 실리콘의 Neural Engine, Intel Meteor Lake의 VPU(비전·딥러닝 추론), Qualcomm 스마트폰 프로세서의 가속기(SNPE API), AMD Ryzen AI. 구글의 [Edge TPU](#edge-tpu)도 같은 역할의 전용 칩이다.
- **GPU와 차이**: GPU는 CUDA·OpenCL 같은 범용 병렬 파이프라인을 낮은 정밀도로 확장한 성격이 강하고, 일부 GPU는 저정밀 행렬곱 전용 유닛을 추가한다. NPU는 처음부터 신경망 연산에 맞춰 설계한다.
- **쓰는 법**: 앱은 [LiteRT](#tflite) 같은 런타임이 연산을 NPU에 넘기고, NPU가 못 하는 연산은 CPU로 되돌아간다([CPU 폴백](#cpu-fallback)).

## 그림으로 보기
```mermaid
flowchart LR
    M["모델 .tflite 등"] --> R["런타임"]
    R --> N["NPU<br/>저정밀 행렬곱"]
    R --> G["GPU"]
    R --> C["CPU<br/>지원 안 되는 연산"]
```

```mermaid
flowchart TD
    CPU["CPU: 범용·유연"] --- X["같은 칩 안에서 역할 분담"]
    GPU["GPU: 대규모 병렬"] --- X
    NPU["NPU: 신경망 전용·저전력"] --- X
```

## 예시
- 휴대폰 카메라의 실시간 인물 분리, 노트북의 화상회의 배경 흐림·소음 제거를 NPU가 맡아 배터리를 아낀다.
- 교육: "같은 일을 CPU·GPU·NPU가 할 때 속도·전력·유연성"을 3열 표로 채우게 하고, TOPS 숫자를 볼 때 "몇 비트 기준인가?"를 묻게 한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| NPU | 신경망 전용, 저전력, 기기 내장 |
| GPU | 범용 병렬 연산, 학습·대형 추론에 강함 |
| TPU | Google의 신경망 가속기 계열, [Edge TPU](#edge-tpu)는 기기용 |
| [온디바이스 AI](#on-device-ai) | NPU가 맡는 사용 방식 |
| TOPS | 연산 종류에 따라 값이 달라지는 속도 지표 |

## 더 읽을거리
- [Neural processing unit (Wikipedia)](https://en.wikipedia.org/wiki/Neural_processing_unit) — 정의·설계 경향·지원 정밀도·TOPS.
- [LiteRT overview (Google AI Edge)](https://developers.google.com/edge/litert) — NPU 가속을 쓰는 기기용 런타임.
