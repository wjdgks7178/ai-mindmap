# 개방형 표준

> 특정 회사가 아니라 공개된 규격으로 만들어 누구나 구현할 수 있게 한 표준. AI 칩에서는 CUDA 같은 사유 플랫폼 종속을 줄이는 수단으로 제시된다.

## 쉽게 말하면
전기 콘센트 규격이 하나면 어느 회사 가전이든 꽂을 수 있듯, 코드 규격이 열려 있으면 어느 회사 칩에서든 같은 프로그램을 돌릴 수 있다. 칩 회사가 바뀌어도 코드를 거의 안 고친다는 것이 약속이다.

## 자세히
(Intel 기술 글 기준. Intel이 oneAPI를 내놓은 당사자라 이해관계가 있는 자료임을 전제로 읽는다.)
- **문제 인식**: 글은 CUDA의 "사유·비공개 소스" 성격 때문에 연구소·스타트업·기업이 CUDA에 의존한다고 주장하고, GPU 공급 부족이 이를 악화시킨다고 본다.
- **oneAPI·SYCL**: Intel이 2019년 CUDA 대안으로 oneAPI를 시작했다. SYCL은 표준 C++로 CPU·GPU·FPGA 등에서 돌아가는 개방형·로열티 무료·교차 플랫폼 추상화 계층이고, oneAPI는 SYCL에 컴파일러·라이브러리·도구를 묶은 것이다.
- **UXL 재단**: Linux Foundation 산하 Joint Development Foundation이 운영하며 개방형 가속 컴퓨팅 표준을 목표로 한다. 글에 나온 회원은 Arm·Fujitsu·Google Cloud·Intel·Qualcomm 등.
- **HIP에 대한 비판**: 글은 HIP이 ROCm이나 CUDA 런타임에 의존하는 호환 래퍼이며 사유 CUDA 라이브러리에 의존해 "조금 더 큰 담장 정원"일 뿐이라 한다(경쟁사 입장). 반대로 AMD는 HIP·HIPIFY를 CUDA에서 벗어나는 현실적 경로로 제시하고, Cornell CVW는 HIP을 성능 영향이 거의 없는 얇은 계층으로 설명한다.
- **성능 주장**: Intel 글은 H100(CUDA 대비)과 MI250(HIP 대비) 비교 그림을 인용하나 본문에 구체 수치가 없었다. 독립 검증이 필요하다.
- 개방형이라고 곧바로 전환 비용이 0이 되진 않는다. 라이브러리 생태계와 최적화 수준이 별개 문제다(해석, [전환 비용](#switching-cost)).

## 그림으로 보기
```mermaid
flowchart TB
    C["사유 플랫폼: CUDA"] --> N["NVIDIA GPU만"]
    O["개방형: SYCL / oneAPI"] --> M["CPU·GPU·FPGA 여러 벤더"]
```

```mermaid
flowchart LR
    U["UXL 재단"] --> S["개방형 가속 표준"]
    S --> I["Intel·Arm·Google Cloud·Qualcomm 등"]
```

## 예시
- 정부·공공 조달에서 "특정 벤더 전용 API 금지, 개방형 표준 우선"을 요구사항에 넣는다(일반적 활용 예).
- 여러 칩 클라우드를 섞어 쓰는 팀이 SYCL 또는 프레임워크 추상화 위에서 개발.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 개방형 표준 | 규격 공개, 다중 구현 |
| 오픈소스 | 소스 코드 공개(표준과 별개) |
| [HIP](#hip) | CUDA 닮은 AMD 모델, 오픈 소스지만 CUDA 호환 지향 |
| [벤더 종속](#vendor-lock-in-ai-chips) | 이 표준이 완화하려는 상태 |

## 더 읽을거리
- [oneAPI: a viable alternative to CUDA lock-in (Intel)](https://www.intel.com/content/www/us/en/developer/articles/technical/oneapi-a-viable-alternative-to-cuda-lock-in.html) — 이해관계 있는 자료
- [GPU portability interfaces (Cornell CVW)](https://cvw.cac.cornell.edu/gpu-migration-portability/gpu-portability-solutions/gpu-portability-interfaces) — 중립적 이식성 설명
