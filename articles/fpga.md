# FPGA

> FPGA(Field-Programmable Gate Array)는 **제조 후에도 회로를 반복해서 다시 프로그래밍할 수 있는 반도체**다. 작은 논리 블록과 배선을 원하는 대로 연결해 하드웨어 자체를 바꾼다. 전용 칩(ASIC)보다 효율은 낮지만 수정이 자유롭고 초기 비용이 적다.

## 쉽게 말하면
레고 블록 판이다. 같은 부품으로 오늘은 자동차, 내일은 비행기를 만든다. 접착제로 고정한 완성품(ASIC)은 더 튼튼하고 정교하지만 고칠 수 없다. FPGA는 "회로를 소프트웨어처럼 고쳐 가며 실험"할 수 있는 하드웨어다.

## 자세히
(위키백과 FPGA 기준)
- **구조**: 설정 가능한 논리 블록(CLB), 입출력 패드, 배선 채널의 격자. 각 논리 셀은 보통 룩업 테이블(LUT), 전가산기, D 플립플롭을 가진다. 고급 제품은 곱셈기·DSP 블록·내장 메모리·프로세서 코어·고속 트랜시버 같은 **하드 블록**을 더한다.
- **개발**: VHDL·Verilog 같은 HDL로 설계하고 합성 → 배치·배선 → 타이밍 분석 → 시뮬레이션을 거쳐 **비트스트림**을 만들어 JTAG이나 외부 메모리로 올린다. OpenCL과 고수준 합성(HLS)으로 C 기반 개발도 가능하다. 대부분 SRAM 기반이라 외부 부팅 장치가 필요하다.
- **FPGA 대 ASIC**: FPGA는 현장 업데이트, 부분 재구성, 낮은 NRE가 장점이라 소량 생산·프로토타입에 맞다. ASIC은 NRE가 크지만 개당 단가가 낮다. 위키가 인용한 2006년 연구는 FPGA 설계가 ASIC 대비 평균 면적 약 40배, 동적 전력 약 12배, 속도 1/3이라고 했다(오래된 수치, 현대 제품엔 다를 수 있음).
- **업체**: Xilinx(현 AMD)와 Altera(2024년 2월 인텔에서 분사)가 오랜 선두이며 2016년엔 합쳐 시장의 거의 90%였다. Lattice, Microchip, Achronix, Efinix, GOWIN 등도 있다.
- **데이터센터·AI**: 마이크로소프트가 2014년 Bing 가속에 FPGA를 쓰기 시작해 2018년 다른 Azure 워크로드로 확대했고 와트당 성능 이점을 들었다(Project Catapult). 최근 장치는 FPGA 패브릭과 AI 엔진을 통합한다.
- **AI 쓰임의 성격**: 모델 구조가 자주 바뀌거나 지연 시간이 중요한 추론, 특수 입출력이 필요한 엣지에서 쓰인다. 대형 학습은 GPU가 주류다(일반 서술).

## 그림으로 보기
```mermaid
flowchart LR
    H["HDL / HLS 설계"] --> S["합성·배치·배선"]
    S --> B["비트스트림"]
    B --> F["FPGA에 로드<br/>회로가 구성됨"]
    F --> R["언제든 재구성"]
```

```mermaid
flowchart TB
    A["논리 셀: LUT + 가산기 + 플립플롭"] --> C["CLB"]
    C --> G["격자 + 배선"]
    G --> HB["하드 블록: DSP·메모리·트랜시버"]
```

## 예시
- 네트워크 장비의 패킷 처리, 금융 초저지연 거래, 위성 신호 처리처럼 **요구가 자주 바뀌거나 물량이 적은** 분야.
- AI 칩 개발 초기에 FPGA로 설계를 검증한 뒤 ASIC으로 옮기는 흐름(일반적 사례).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| FPGA | 재구성 가능, 낮은 NRE, 단가·전력 높음 |
| [ASIC](#asic) | 고정 기능, 높은 NRE, 최고 효율 |
| GPU | 고정된 병렬 프로세서, 소프트웨어로 프로그램 |
| CPLD | 더 작은 프로그래머블 로직 장치(일반 서술) |

## 더 읽을거리
- [Field-programmable gate array (Wikipedia)](https://en.wikipedia.org/wiki/Field-programmable_gate_array) — 구조·개발·업체·데이터센터(직접 읽음)
- [Application-specific integrated circuit (Wikipedia)](https://en.wikipedia.org/wiki/Application-specific_integrated_circuit) — ASIC과의 비교
