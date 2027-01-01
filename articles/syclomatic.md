# SYCLomatic

> CUDA 코드를 **SYCL C++로 옮겨 주는 오픈소스 이전(마이그레이션) 도구**. 명령어는 `c2s`(별칭 `dpct`)이고, 변환 결과는 SYCL을 지원하는 어떤 컴파일러로도 빌드할 수 있다. 다만 공식 문서도 "최종 편집과 검증은 개발자의 수작업"이라고 밝힌다.

## 쉽게 말하면
CUDA라는 한 회사 전용 언어로 쓴 책을, 여러 회사 기기에서 읽을 수 있는 표준어(SYCL)로 번역하는 **초벌 번역기**다. 대부분의 문장은 자동으로 옮기지만 번역기가 확신하지 못한 곳에는 "여기 확인하세요"라는 주석(경고)을 달아 주고, 마무리 교정은 사람이 한다.

## 자세히
(SYCLomatic GitHub·공식 시작 문서 기준)
- **역할**: 기존 코드를 SYCL(이기종 프로그래밍 모델)로 이전하도록 돕는다. 주 용도는 CUDA → SYCL. 결과는 SYCL 호환 컴파일러로 컴파일한다. Intel DPC++ Compatibility Tool을 NVIDIA·AMD GPU 등 비인텔 장치에 쓰는 안내도 링크돼 있으나 두 도구의 정확한 관계는 페이지에 명시가 없다.
- **명령**: `c2s`가 본 실행 파일이며 `dpct`는 별칭. `c2s --version`으로 설치 확인.
  - 단일 파일: `dpct source.cpp`
  - 컴파일 데이터베이스로 전체: `dpct -p=<compilation-db 경로>`
  - 폴더 지정: `dpct --in-root=foo --out-root=bar` (`--out-root`가 없으면 `dpct_output`에 저장)
  - CUDA 헤더 위치: `--cuda-include-path=<경로>` (CUDA 헤더가 도구에 접근 가능해야 함)
- **지원 CUDA 버전**: 8.0, 9.x, 10.x, 11.x, 12.0~12.9. 빌드 요구: CMake 3.14+, Python 3, Ninja, Linux에서 GCC 7.5+ 또는 Windows에서 Visual Studio 2019/2022. 알려진 한계: SYCL 2020 지원 진행 중, 32비트 호스트/타깃 미지원.
- **경고 주석**: 변환된 코드에 `DPCT1xxx` 경고가 붙는다. 예로 `DPCT1003`은 "이전된 API가 오류 코드를 반환하지 않아 (*,0)을 삽입했다"는 뜻이다. SYCL은 오류 코드 대신 **예외**로 오류를 알리기 때문에 try 블록으로 감싸고 기존 상태 변수에 0을 대입한다. 진단 참조 문서에서 코드별 해결 방법을 찾는다.
- **실습 흐름**(공식 예제 벡터 덧셈): `dpct --in-root=. src/vector_add.cu` → `dpct_output/src/vector_add.dp.cpp` 생성 → 경고 검토 → 불필요한 상태 변수 수작업 삭제 → `icpx -fsycl ... vector_add.dp.cpp`로 컴파일 → `ONEAPI_DEVICE_SELECTOR=*:cpu ./vector_add`로 CPU에서 실행.
- **비교**: AMD의 [HIPIFY](#hipify)가 CUDA → HIP 변환이라면 SYCLomatic은 CUDA → SYCL 변환이다. 둘 다 자동 변환은 초벌이다.
- **라이선스**: 저장소가 LICENSE 파일을 언급하지만 이 글에서는 종류를 확인하지 못했다.

## 그림으로 보기
```mermaid
flowchart LR
    C["CUDA 소스 .cu"] --> M["c2s / dpct"]
    M --> S["SYCL 소스 .dp.cpp<br/>+ DPCT 경고"]
    S --> R["수작업 정리·검증"]
    R --> B["SYCL 컴파일러로 빌드<br/>여러 장치에서 실행"]
```

```mermaid
flowchart TB
    CU["CUDA"] -->|"HIPIFY"| HIP["HIP → AMD·NVIDIA"]
    CU -->|"SYCLomatic"| SY["SYCL → Intel·기타 장치"]
```

## 예시
- 벡터 덧셈 예제를 변환해 경고 `DPCT1003`이 붙은 줄을 찾아 보고, 오류 처리 방식이 예외 기반임을 확인한다.
- 전환 비용을 알아보려면 작은 커널 몇 개만 먼저 변환해 경고 수와 수작업 시간을 잰다([시범 이식](#pilot-porting)).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| SYCLomatic | CUDA → SYCL 이전 도구 |
| [HIPIFY](#hipify) | CUDA → HIP 변환 도구 |
| [SYCL](#sycl) | 대상이 되는 프로그래밍 모델 |
| [UXL 재단](#uxl-foundation) | SYCL·oneAPI 등 개방형 표준을 키우는 협의체 |

## 더 읽을거리
- [oneapi-src/SYCLomatic](https://github.com/oneapi-src/SYCLomatic) — 개요·지원 버전(직접 읽음)
- [SYCLomatic 시작하기](https://oneapi-src.github.io/SYCLomatic/get_started/index.html) — 명령과 예제(직접 읽음)
