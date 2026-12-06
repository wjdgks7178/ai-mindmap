# FPGA와 ASIC

> GPU 말고도 AI 계산을 맡는 **맞춤형 가속기** 두 종류. FPGA는 만든 뒤에도 회로를 다시 짤 수 있는 칩, ASIC은 한 가지 목적에 맞게 굳혀서 만든 전용 칩이다(구글 TPU가 대표).

## 쉽게 말하면
레고(FPGA)와 금형 제품(ASIC)의 차이다. 레고는 언제든 다시 조립하니 시제품에 좋지만 같은 모양을 만들면 부피가 크고 비효율적이다. 금형은 처음 만들 때 비용이 크지만 대량으로 찍으면 싸고 빠르고 전력도 적게 든다. GPU는 그 사이의 "범용이지만 병렬에 강한 기성품"이다.

## 자세히
- **FPGA**: 제조 후 재프로그래밍 가능(일부는 부분 재구성). 초기 개발비(NRE)가 낮고 개당 단가는 높아 소량·연구에 맞는다. 2006년 연구에서 ASIC 대비 면적 약 40배, 동적 전력 12배, 속도는 1/3. 곱셈기·DSP 블록 같은 전용 블록으로 보완한다. 1985년 Xilinx XC2064가 첫 상용 FPGA. Microsoft는 2014년 Bing 가속에 FPGA를 쓰기 시작했고 2018년부터 Azure 데이터센터 전반에 배치했다(Project Catapult). 2019년 이후 AI 엔진을 결합한 FPGA도 나왔다.
- **ASIC**: 제조 후 고정. 대량 생산하면 단가가 낮고 효율이 높지만 설계가 틀리거나 알고리즘이 바뀌면 되돌리기 어렵다.
- **TPU(구글 ASIC)**: 2015년 내부 사용, 2016-05 공개, 2018 클라우드 제공. v1은 256×256 시스톨릭 어레이의 8비트 행렬곱 엔진(28nm, 추론 전용). v2(2017)에 HBM·bfloat16 도입으로 학습 가능. v4(2021, 7nm), v5e·v5p(2023), v6e Trillium(2024), v7 Ironwood(2025, FP8, 최대 4,614 TFLOP/s), v8t(학습)·v8i(추론)(2026). 위키피디아 기준이며 수치는 주장·공표값이다.
- **GPU와의 차이**: TPU는 래스터화·텍스처 하드웨어가 없고 저정밀 대량 연산에 집중. LLM은 TPU를 추론에, GPU를 학습에 쓰는 경우가 많다고 한다(위키 서술).
- 선택 기준: 알고리즘이 자주 바뀜 → GPU/FPGA, 대량·고정 워크로드 → ASIC(해석).

## 그림으로 보기
```mermaid
flowchart LR
    A["CPU<br/>범용·순차"] --> B["GPU<br/>범용 병렬"] --> C["FPGA<br/>재구성 가능"] --> D["ASIC·TPU<br/>전용·최고 효율"]
```

```mermaid
flowchart TD
    Q{"알고리즘이 자주 바뀌나?"} -->|"예"| G["GPU 또는 FPGA"]
    Q -->|"아니오"| V{"생산량이 큰가?"}
    V -->|"예"| AS["ASIC"]
    V -->|"아니오"| FP["FPGA"]
```

## 예시
- 구글: 검색·번역 추론을 TPU로 돌려 데이터센터 전력을 줄임.
- Microsoft: Bing 순위 계산을 FPGA로 가속(2014).
- 교육 포인트: "AI 반도체 경쟁"을 범용성-효율의 맞바꿈으로 설명.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| FPGA | 재프로그래밍 가능, 개발비 낮음, 개당 비쌈 |
| ASIC | 고정, 개발비 큼, 대량 시 효율·단가 우수 |
| [GPU](#gpgpu) | 병렬 범용 프로세서 |
| TPU | 구글의 AI용 ASIC |

## 더 읽을거리
- [Tensor Processing Unit (Wikipedia)](https://en.wikipedia.org/wiki/Tensor_Processing_Unit) — 세대별 사양.
- [Field-programmable gate array (Wikipedia)](https://en.wikipedia.org/wiki/Field-programmable_gate_array) — 재구성성, 비용, Microsoft Catapult.
