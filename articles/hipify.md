# HIPIFY

> NVIDIA CUDA로 쓴 GPU 코드를 AMD의 HIP C++로 자동 변환해 주는 오픈소스 도구 모음. 두 가지가 있다: Clang으로 코드를 정밀 분석하는 `hipify-clang`, 정규식으로 치환하는 가벼운 `hipify-perl`.

## 쉽게 말하면
영어로 쓴 설명서를 다른 언어로 옮기는 번역기와 같다. 대부분의 문장은 자동으로 바뀌지만 전문 용어나 관용구, 번역이 없는 외부 자료는 사람이 손봐야 한다. CUDA 코드를 AMD GPU에서 돌리려면 이 번역기로 초벌을 만들고 사람이 다듬는다.

## 자세히
(AMD ROCm HIPIFY 공식 문서 기준)
- **역할**: CUDA의 API 호출·커널 실행 구문을 HIP 대응 항목으로 치환한다. HIP 코드는 AMD GPU(ROCm)와 NVIDIA GPU 양쪽에서 빌드될 수 있어 "이식 가능한 GPU 코드"로 옮기는 길이다([HIP](#hip)).
- **hipify-clang**: Clang 기반. CUDA 코드를 실제로 **파싱**해서 구문 변화, API 호출, 커널 실행 차이를 다룬다. CUDA 설치가 필요하다.
  - 예: `hipify-clang square.cu --cuda-path=/usr/local/cuda-13.2 -I <include경로>` (문서 예시의 CUDA 경로는 버전에 따라 다름).
  - Clang 옵션은 `--` 뒤에: `hipify-clang cpp17.cu --cuda-path=... -- -std=c++17`.
  - 여러 파일 동시 변환, `-p`로 compile_commands.json 사용 가능.
  - `--print-stats`로 파일별 변환·미변환 참조 수와 변환 비율을 보고, `--print-stats-csv`로 CSV 출력.
- **hipify-perl**: hipify-clang에서 **생성된** 펄 스크립트로 정규식 치환 위주다. 쉽고 CUDA 설치나 서드파티 도구가 필요 없지만 매크로 확장, 네임스페이스, 일부 템플릿, 호스트/디바이스 함수 구분, 헤더 삽입, 복잡한 인자 목록에서 약하다. 예: `hipify-perl square.cu -o square.cu.hip`. 더 정확한 변환은 hipify-clang을 권장.
- **한계**: 모든 CUDA 코드를 자동 변환할 수는 없고 수작업이 필요한 경우가 많다. HIP이 CUDA 완전 대체는 아니며, HIP 대응이 없는 CUDA 라이브러리·서드파티 라이브러리는 변환할 수 없고, NVIDIA용으로 튜닝한 코드는 AMD에서 성능을 위해 재작업이 필요하다.
- **권장 절차**(문서 요지): 변환 후 코드를 검토하고, 지원되지 않는 구문을 교체하고, 디버깅·테스트한 뒤 AMD GPU에 맞게 최적화한다.
- **라이브러리 대응**: cuBLAS 호출은 [hipBLAS](#hipblas) 같은 호환 라이브러리 호출로 바뀐다(예로 든 일반론).

## 그림으로 보기
```mermaid
flowchart LR
    C["CUDA 소스 .cu"] --> H["HIPIFY<br/>clang 또는 perl"]
    H --> P["HIP C++"]
    P --> A["AMD GPU ROCm"]
    P --> N["NVIDIA GPU"]
```

```mermaid
flowchart TB
    Q{"정확도가 중요한가"} -->|"예"| CL["hipify-clang<br/>파싱·분석"]
    Q -->|"빠른 초벌"| PL["hipify-perl<br/>정규식 치환"]
    CL --> R["수작업 검토"]
    PL --> R
```

## 예시
- `hipify-perl kernel.cu -o kernel.hip.cpp` 후 `hipcc`로 빌드하며 남은 오류를 고친다.
- 변환 통계로 "전체 중 몇 %가 자동 변환됐나"를 보고 이식 공수를 가늠한다(`--print-stats`).
- 교육 소재: AI 인프라에서 벤더 종속(lock-in)을 줄이는 방법 사례.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| hipify-clang | 파싱 기반 정밀 변환, CUDA 필요 |
| hipify-perl | 정규식 기반 간편 변환 |
| [HIP](#hip) | 이식형 GPU 프로그래밍 API |
| ZLUDA 등 호환 계층 | 변환 없이 바이너리를 실행(다른 접근, 이 글에서 미확인) |

## 더 읽을거리
- [HIPIFY 문서](https://rocm.docs.amd.com/projects/HIPIFY/en/latest/) — 개요·한계(직접 읽음)
- [hipify-clang 사용법](https://rocm.docs.amd.com/projects/HIPIFY/en/latest/how-to/hipify-clang.html) — 명령 예시(직접 읽음)
- [hipify-perl 사용법](https://rocm.docs.amd.com/projects/HIPIFY/en/latest/how-to/hipify-perl.html) — 장단점(직접 읽음)
