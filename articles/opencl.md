# OpenCL

> GPU·CPU·FPGA·DSP 등 서로 다른 회사의 연산 장치를 같은 방식으로 병렬 프로그래밍하게 해 주는 개방형 표준. NVIDIA 전용인 [CUDA](#cuda)의 벤더 독립 대안이다.

## 쉽게 말하면
콘센트 규격과 같다. CUDA는 한 회사 전용 플러그라 그 회사 제품에서만 꽂힌다. OpenCL은 공통 규격이라 여러 회사의 장치에 꽂힌다. 대신 공통 규격이라 각 장치의 특기를 끝까지 짜내기는 어렵다.

## 자세히
- **유래**: Apple이 처음 개발해 상표를 갖고, AMD·IBM·Qualcomm·Intel·NVIDIA와 다듬어 Khronos Group에 넘겼다. Khronos 컴퓨트 워킹그룹 구성 2008-06-16, OpenCL 1.0 승인 2008-12-08, Apple이 Mac OS X Snow Leopard(2009-08-28)에 탑재. 현재 관리는 Khronos.
- **버전**: 1.1(2010-06) · 1.2(2011-11) · 2.0(2013-11, 공유 가상 메모리) · 2.1(2015-11) · 2.2(2017-05) · **3.0(2020-09-30)**: 1.2를 필수 기반으로 하고 2.x 기능은 선택으로. Khronos 페이지는 **OpenCL 3.1**(SPIR-V 입력 필수)을 최신으로 소개한다(날짜는 확인 못 함).
- **실행 모델**: 호스트(보통 CPU)가 장치에 **커널**을 던진다. 커널은 수많은 work-item이 병렬로 실행한다(예: 행렬-벡터 곱에서 한 work-item이 한 행). 메모리는 global·constant·local·private 4단계. 프로그램은 실행 시점에 컴파일되어 이식성이 높다.
- **커널 언어**: OpenCL C, C++ for OpenCL(Clang, 대부분의 C++17).
- **지원 장치·업체**: CPU, GPU, DSP, FPGA, 추론 전용 칩. AMD·Arm·Intel·NVIDIA·Qualcomm 구현.
- **CUDA와 성능**: 2011 델프트 연구에서 NVIDIA 하드웨어에서 CUDA가 최대 30% 우세(수작업 최적화로 격차 축소 가능), D-Wave 연구에서는 OpenCL 커널이 13~63% 느렸다.
- **주변 표준**: SYCL(상위 C++ 모델)과 Vulkan은 별개 표준. SPIR-V가 공통 중간 표현이다. 딥러닝에서의 현황은 이 글의 출처에서 확인하지 못했다.

## 그림으로 보기
```mermaid
flowchart TD
    H["호스트 CPU<br/>커널 제출"] --> D1["NVIDIA GPU"]
    H --> D2["AMD GPU"]
    H --> D3["Intel CPU·GPU"]
    H --> D4["FPGA·DSP"]
```

```mermaid
flowchart LR
    K["커널 하나"] --> W1["work-item 1"]
    K --> W2["work-item 2"]
    K --> W3["work-item N"]
    W1 --> R["결과 버퍼"]
    W2 --> R
    W3 --> R
```

## 예시
- 영상 필터: 이미지 각 픽셀을 work-item 하나가 처리 → GPU가 없는 노트북에서도 CPU 장치로 실행.
- 교육 포인트: "한 회사 기술(CUDA)에 묶이는 위험(벤더 종속)과 표준의 이식성"을 사례로 토론.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| OpenCL | 여러 업체 장치용 개방 표준 |
| [CUDA](#cuda) | NVIDIA 전용, 라이브러리·생태계 풍부 |
| SYCL | OpenCL 위에 얹는 현대 C++ 모델(별도 표준) |
| Vulkan | 그래픽 중심 표준(컴퓨트도 가능) |

## 더 읽을거리
- [Khronos: OpenCL](https://www.khronos.org/opencl/) — 표준 개요, 3.1, SPIR-V, SYCL·Vulkan과의 관계.
- [OpenCL (Wikipedia)](https://en.wikipedia.org/wiki/OpenCL) — 역사, 버전표, 실행 모델, CUDA 비교.
