# UXL 재단(Unified Acceleration Foundation)

> 특정 제조사의 GPU에 묶이지 않는 **개방형·벤더 중립 가속기 프로그래밍 표준**을 만들려는 업계 협의체. 2023년 9월 인텔의 oneAPI에서 출발해 Linux Foundation 산하로 출범했고, "CUDA 종속 벗어나기"를 주요 동기로 소개된다.

## 쉽게 말하면
전기 콘센트 규격이 나라마다 달라서 만든 **국제 표준 콘센트 협회**다. GPU 세계에서는 엔비디아의 CUDA가 사실상 표준이라 다른 제조사 칩은 소프트웨어를 다시 써야 한다. UXL은 "어느 회사 칩에서도 같은 코드가 돌게 하자"는 공동 작업장이다.

## 자세히
- **이름·성격**: 정식 명칭 Unified Acceleration Foundation. 공식 사이트는 "Joint Development Foundation Project"라고 소개하고, 언론은 Linux Foundation 산하로 2023년 9월 출범했다고 쓴다(사이트 자체에는 설립일·Linux Foundation 언급이 없었다).
- **목표**: 개방적이고 벤더 중립적인 가속기 프로그래밍 표준과 관련 오픈소스 프로젝트에 대해 업계가 협업해 **이식성·성능·출시 시간 단축**을 노린다.
- **운영 멤버(steering members)**: 공식 사이트에는 AMD(로고만), Arm, Fujitsu, Google Cloud, Imagination, Intel, Qualcomm, Samsung이 있다. 출범 당시 보도에서는 AMD와 NVIDIA가 빠졌다고 지적했고(2023~2024 기사), 이후 AMD가 멤버 목록에 나타난다 — 정확한 가입 시점은 이 글에서 확인하지 못했다.
- **프로젝트**(사이트 기준): oneDPL, oneDNN, oneCCL, oneDAL, oneTBB, oneMath. 인텔이 oneAPI 사양과 여러 오픈소스를 기여했고, SYCL은 뉴스에서 중심 기술로 언급된다.
- **거버넌스**: 운영위원회(Steering Committee)가 있고(2023~2025 위원장 Rod Burns), 실무는 워킹 그룹과 특별 관심 그룹(SIG)이 맡는다.
- **현실적 평가(해석)**: CUDA는 라이브러리·도구 생태계가 두텁기 때문에, 표준 사양과 오픈소스 구현이 실제 성능과 사용성으로 경쟁할 수 있는지가 관건이다. 2024년 보도는 사양 공개를 그해 4분기 목표로 전했다(당시 계획, 이행 여부는 미확인).
- **관련**: AMD는 자체 [HIP](#hip)·[HIPIFY](#hipify) 경로를 별도로 운영한다. 표준화와 제조사 자체 호환 계층은 서로 다른 접근이다.

## 그림으로 보기
```mermaid
flowchart LR
    C["CUDA<br/>NVIDIA 중심"] -.->|"종속 우려"| U["UXL 재단<br/>벤더 중립 표준"]
    I["Intel oneAPI"] --> U
    U --> P["oneDNN, oneMath, oneTBB…"]
```

```mermaid
flowchart TB
    S["steering committee"] --> W["워킹 그룹"]
    S --> SG["특별 관심 그룹 SIG"]
    W --> PR["오픈소스 프로젝트 기여"]
```

## 예시
- 기업 IT 전략: GPU 구매처를 다변화하려면 소프트웨어 스택이 특정 제조사에 묶이지 않아야 한다 → UXL·HIP·Triton 같은 이식 경로를 비교.
- 교육 소재: 표준화 기구가 기술 종속을 푸는 방식의 사례(웹, USB-C 등과 비교).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| UXL 재단 | 벤더 중립 표준을 만드는 협의체 |
| oneAPI | UXL이 물려받은 인텔 주도 사양·도구 |
| [HIP](#hip) | AMD 주도 이식형 프로그래밍 모델 |
| CUDA | NVIDIA 독자 플랫폼 |

## 더 읽을거리
- [UXL Foundation](https://uxlfoundation.org/) — 사명·멤버·프로젝트(직접 읽음)
