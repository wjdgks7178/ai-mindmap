# CDNA 아키텍처

> AMD의 **데이터센터 AI·HPC용 GPU 설계 계열**. 게임용 RDNA와 갈라져 나왔고, 행렬 연산 전용 유닛(Matrix Core, MFMA)과 HBM 메모리를 중심으로 한다. MI100(CDNA) → MI200(CDNA2) → MI300(CDNA3) → MI350(CDNA4)로 이어진다.

## 쉽게 말하면
같은 제조사의 자동차라도 승용차(게임용 RDNA)와 화물 트럭(데이터센터용 CDNA)은 설계가 다르다. CDNA는 "화면에 그리는 기능"을 줄이고 **대량의 행렬 곱셈을 처리하는 화물 적재 능력**에 집중한 트럭이다. 세대가 올라갈수록 짐칸(메모리)이 커지고 작은 상자(저정밀 숫자)를 더 촘촘히 싣는다.

## 자세히
- **세대**(ROCm 성능 모델 문서 기준):
  - CDNA(MI100): 단일 다이.
  - CDNA2(MI210·MI250·MI250X): 패키지당 최대 두 개의 그래픽 컴퓨트 다이(GCD). FP64·FP16·BF16·INT8 GEMM 지원, TF32·FP8 미지원.
  - CDNA3(MI300A·MI300X·MI325X): 열두 개쯤의 칩렛이 하나의 논리 프로세서를 이루고, 컴퓨트·메모리 분할 모드가 있다. TF32와 FP8/BF8까지 지원([MI300X](#mi300x)).
  - CDNA4(MI350X·MI355X): CDNA3처럼 멀티 다이 칩렛이지만 **I/O 다이(IOD) 2개**. CDNA3와 같은 자료형을 지원하되 TF32 GEMM은 제외([MI355X](#mi355x)).
- **컴퓨트 유닛(CU)**(HIP 문서): SIMD 4개 × 단정밀도 ALU 16개 = CU당 64 ALU. 벡터 레지스터 파일 CU당 256~512KiB, 벡터 L1 캐시 보통 16KB. **웨이브프론트(워프) 크기는 CDNA에서 64**, RDNA는 32다. 이론상 CU당 최대 40개 웨이브프론트가 동시에 올라갈 수 있다(MI200은 32).
- **LDS**(공유 메모리): CDNA~CDNA3는 32뱅크×4바이트 = 사이클당 128B, CDNA4는 64뱅크로 256B/사이클.
- **매트릭스 코어(MFMA)**: MI100부터 제공. INT8·FP16·BF16·FP32를 지원하며 `v_mfma_f32_16x16x4f16`처럼 16×16 타일 곱을 한 명령으로 처리한다.
- **메모리 계층**: L2는 CDNA에서 32채널, 256바이트 간격 인터리브. 마지막 수준(L3/Infinity Cache)은 MI300X·MI355X 모두 256MiB(ROCm 사양표).
- **설계 요점**: 패키징이 단일 다이 → 다중 GCD → 칩렛 + 분할 모드 → 2 IOD로 복잡해지고, 저정밀 지원이 넓어졌다(FP8는 CDNA3부터).
- **해석**: 세대 정보는 ROCm 문서를 토대로 했고 성능 수치는 제품별로 다르다. 자세한 구조 다이어그램은 AMD 백서를 확인하라.

## 그림으로 보기
```mermaid
flowchart LR
    A["CDNA<br/>MI100 단일 다이"] --> B["CDNA2<br/>MI200 2 GCD"]
    B --> C["CDNA3<br/>MI300 칩렛"]
    C --> D["CDNA4<br/>MI350 2 IOD"]
```

```mermaid
flowchart TB
    CU["CU 하나"] --> S["SIMD 4개<br/>각 ALU 16"]
    CU --> M["Matrix Core MFMA"]
    CU --> L["LDS · 벡터 L1"]
    CU --> W["웨이브프론트 64 스레드"]
```

## 예시
- 프로파일링: ROCm Compute Profiler가 GPU를 System Speed-of-Light, CU, L2(TCC), 셰이더 엔진, 명령 처리기 단위로 나눠 병목을 보여 준다(문서 구조).
- 커널을 쓸 때 웨이브프론트 64에 맞춰 블록 크기를 64의 배수로 잡는다(일반 지침).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| CDNA | 데이터센터용, 행렬 코어·HBM 중심 |
| RDNA | 게임용, 웨이브프론트 32 |
| NVIDIA 스트리밍 멀티프로세서 | 용어·구조가 다른 대응 개념(이 글에서 직접 비교 출처 없음) |
| [MI300X](#mi300x) | CDNA3 제품 |

## 더 읽을거리
- [ROCm Compute Profiler: CDNA 성능 모델](https://rocm.docs.amd.com/projects/rocprofiler-compute/en/latest/conceptual/cdna/cdna-performance-model.html) — 세대 비교(직접 읽음)
- [HIP 하드웨어 구현](https://rocm.docs.amd.com/projects/HIP/en/latest/understand/hardware_implementation.html) — CU·웨이브프론트·LDS(직접 읽음)
- [ROCm GPU 아키텍처 사양표](https://rocm.docs.amd.com/en/latest/reference/gpu-arch-specs.html)
