# 전환 비용

> 이미 쓰던 플랫폼(예: NVIDIA CUDA)에서 다른 플랫폼(예: AMD ROCm)으로 옮길 때 드는 코드 수정·검증·재튜닝 등의 비용. 벤더 종속을 만드는 핵심 요인이다.

## 쉽게 말하면
이사 비용과 같다. 새 집이 더 싸더라도 짐 싸고 가구 맞추는 비용이 크면 그냥 눌러앉는다. AI 개발에서는 "코드를 새 칩에 맞게 고치고, 결과가 같은지 확인하고, 속도를 다시 맞추는 일"이 이사 비용이다.

## 자세히
- **비용의 구성**(해석 정리): ① 코드 변환, ② 라이브러리 대체, ③ 정확성 검증, ④ 성능 재튜닝, ⑤ 팀 학습.
- **CUDA → HIP**(Cornell CVW): 문법이 매우 비슷해 대부분의 API 호출은 이름 변환이고, 핵심 기능(메모리 할당·커널 실행)만 쓰는 코드는 비교적 쉽게 이식된다. 고급 기능을 쓰는 코드의 노력은 수치로 제시되지 않았다. 한편 CUDA에서 더 이식성 높은 인터페이스로 옮기면 "NVIDIA 장치에서 약간의 성능 손실"이 따르는 경우가 많다고 한다.
- **HIPIFY 한계**(AMD 문서): 모든 CUDA 코드를 매끄럽게 변환하지 못하고, HIP 대응이 없는 라이브러리는 변환 불가, NVIDIA용 튜닝 코드는 AMD에서 재작업이 필요할 수 있다. [HIP](#hip) 참고.
- **Intel 쪽 주장**: SYCLomatic은 CUDA→SYCL 이전을 "단순하고 단계적인 과정"으로 만든다고 하나, 문서에는 자동 변환 비율이 없었다. (검색 결과 요약에는 90~95%가 있었으나 열어 본 문서에서 확인되지 않았다.) 또한 HIP이 사유 CUDA 라이브러리에 의존한다고 비판하는데, 경쟁사 입장의 글이다.
- **중립 근거 부족**: 이번 조사에서 제3자의 전환 비용 실측 자료는 찾지 못했다. 그러므로 팀의 코드로 소규모 시범 이식을 해 측정하는 것이 가장 믿을 만하다(해석).
- 비용이 클수록 종속이 강해지고, 비용을 낮추려면 [개방형 표준](#open-standards)을 쓴다.

## 그림으로 보기
```mermaid
flowchart LR
    S["CUDA 코드"] --> C["변환"] --> L["라이브러리 대체"] --> V["정확성 검증"] --> T["성능 튜닝"] --> D["새 칩에서 운영"]
```

```mermaid
flowchart TB
    K["전환 비용"] --> A["높음: 커널 직접 최적화·전용 라이브러리"]
    K --> B["낮음: 핵심 API·고수준 프레임워크만 사용"]
```

## 예시
- PyTorch만 쓰는 팀은 [프레임워크 백엔드 지원](#framework-backend-support)만 확인하면 전환 비용이 작다.
- FlashAttention 같은 맞춤 CUDA 커널을 직접 쓰는 팀은 커널 재작성 비용이 크다(해석).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 전환 비용 | 옮길 때 드는 일회성 비용 |
| [벤더 종속](#vendor-lock-in-ai-chips) | 전환 비용 때문에 못 옮기는 상태 |
| 운영 비용 | 쓰는 동안의 비용(전기·임대) |
| 이식성 | 전환 비용을 낮추는 코드의 성질 |

## 더 읽을거리
- [GPU portability interfaces (Cornell CVW)](https://cvw.cac.cornell.edu/gpu-migration-portability/gpu-portability-solutions/gpu-portability-interfaces) — CUDA/HIP 이식성
- [HIPIFY (ROCm 문서)](https://rocm.docs.amd.com/projects/HIPIFY/en/latest/index.html) — 자동 변환의 한계
- [oneAPI: a viable alternative to CUDA lock-in (Intel)](https://www.intel.com/content/www/us/en/developer/articles/technical/oneapi-a-viable-alternative-to-cuda-lock-in.html) — Intel 입장(이해관계자)
