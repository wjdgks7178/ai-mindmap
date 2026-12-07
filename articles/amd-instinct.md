# AMD Instinct

> AMD의 데이터센터용 AI·HPC 가속기 제품군(MI250X → MI300 시리즈 → MI350 시리즈). 소프트웨어는 [ROCm](#rocm)으로 쓴다.

## 쉽게 말하면
NVIDIA의 AI 칩에 맞서는 AMD의 "서버용 그래픽 카드" 라인업이다. 이름 속 숫자가 클수록 최신이고, 특히 **메모리를 많이 싣는 것**이 강점으로 내세워진다. 거대 모델은 메모리에 올라가야 돌아가기 때문이다.

## 자세히
- **세대·메모리**(ROCm 6.4 문서 GPU 사양표 기준, 대역폭 항목은 표에 없음):

| 모델 | 아키텍처 | 메모리 |
|---|---|---|
| MI250X | CDNA2 | 128 GiB |
| MI300A | CDNA3 | 128 GiB |
| MI300X | CDNA3 | 192 GiB |
| MI325X | CDNA3 | 256 GiB |

- **MI350 시리즈**(검색 결과가 인용한 AMD 제품 페이지 문구, 페이지 자체는 접속 오류로 직접 열지 못함): MI355X는 CDNA 4 아키텍처, 3nm 공정 기반 멀티칩. 288GB HBM3E, 최대 8TB/s 대역폭. 모듈당 컴퓨트 다이 8개(다이당 활성 CU 32개, 합 256 CU). MXFP6·MXFP4 같은 FP6·FP4 데이터 형식 지원. 공랭·직접 액체냉각 버전이 있다.
- **성능 주장**: AMD는 이전 세대 대비 최대 4배 AI 연산, 35배 추론 성능을 내세운다(제조사 주장, 독립 벤치마크 확인 필요).
- **주의**: 프리뷰 단계에서 최대 메모리가 256GB로 줄었다는 보도가 있었으나 이후 AMD 공식 자료는 288GB로 표기한다(검색 결과 요약).
- **MI300A**는 CPU+GPU를 합친 APU 구성, MI300X는 GPU 전용(일반적 설명).
- 소프트웨어는 [HIP](#hip)·ROCm을 쓰며 PyTorch 지원 범위가 도입 판단의 핵심이다([프레임워크 백엔드 지원](#framework-backend-support)).
- 제품·가격·출하 사정은 빠르게 바뀌므로 도입 시 AMD 최신 자료를 확인한다.

## 그림으로 보기
```mermaid
flowchart LR
    A["MI250X<br/>CDNA2"] --> B["MI300X / MI325X<br/>CDNA3"] --> C["MI355X<br/>CDNA4"]
```

```mermaid
flowchart TB
    H["Instinct 하드웨어"] --> R["ROCm 소프트웨어 스택"]
    R --> F["PyTorch 등 프레임워크"]
    F --> M["LLM 학습·추론"]
```

## 예시
- 70B급 모델을 한 장에 올리고 싶을 때 메모리가 큰 MI300X(192GiB)가 검토 후보가 된다(해석: 정밀도에 따라 필요량이 달라짐).
- 클라우드 업체가 Instinct 인스턴스를 제공하면 `rocm-smi`로 장치를 확인(일반적 사용 예).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| Instinct | 하드웨어(가속기) |
| [ROCm](#rocm) | 소프트웨어 스택 |
| Radeon | 소비자용 GPU 라인 |
| NVIDIA Hopper·Blackwell | 경쟁 제품군 |

## 더 읽을거리
- [ROCm GPU 아키텍처 사양](https://rocm.docs.amd.com/en/docs-6.4.0/reference/gpu-arch-specs.html) — MI250X~MI325X 메모리
- [AMD Instinct MI355X 제품 페이지](https://www.amd.com/en/products/accelerators/instinct/mi350/mi355x.html) — 검색 결과로만 확인, 직접 열지 못함
