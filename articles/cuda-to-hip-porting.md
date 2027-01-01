# CUDA→HIP 이식 절차

> NVIDIA CUDA 코드를 AMD HIP으로 옮기는 표준 순서: **작동하는 CUDA 빌드에서 시작 → 스캔 → 자동 변환(HIPIFY) → API·매크로 정리 → 컴파일러로 빌드 → 워프 크기 가정 수정 → 테스트**. 자동 변환은 초벌이고 마무리는 사람이 한다.

## 쉽게 말하면
해외 이사 절차와 같다. 먼저 현재 집(작동하는 CUDA 프로그램)이 정상인지 확인하고, 짐을 분류(스캔)하고, 이삿짐센터(HIPIFY)에 맡기고, 새 집 규격(AMD GPU)에 맞지 않는 가구(워프 크기 32 가정 등)를 고친 뒤, 방마다 하나씩 잘 작동하는지 확인한다.

## 자세히
(HIP 공식 이식 가이드 요지)
1. **작동하는 CUDA 빌드에서 출발**: 한 번에 다 옮기지 말고 부분별로 변환 → 테스트를 반복한다.
2. **스캔**: `hipexamine-perl.sh`(또는 hipify-clang용 `hipexamine.sh`)로 어느 파일에 CUDA가 있고 자동 변환이 얼마나 될지 본다([HIPIFY](#hipify)).
3. **변환**: 정밀 변환은 hipify-clang(CUDA가 설치돼 컴파일 가능한 코드 필요), 빠른 변환은 hipify-perl(깨진 코드도 처리). `--inplace`는 원본을 덮어쓰고 `.prehip` 백업을 남긴다. `--roc`는 ROCm 라이브러리를 겨냥한다.
4. **API 대응**: 드라이버 API(`cu*`)는 보통 `hipDrv*`, 모듈·컨텍스트는 `hipModule*`·`hipCtx*`. `hipCtx`는 지원 중단이므로 `hipSetDevice`와 스트림 API를 쓴다.
5. **매크로·헤더**: `__CUDA_ARCH__` 검사를 `__HIP_DEVICE_COMPILE__`이나 `__HIP_ARCH_HAS_*__` 기능 매크로로 바꾼다. 호스트 코드는 매크로 대신 실행 시 장치 속성을 질의한다.
6. **플랫폼 매크로**: GCC·MSVC 같은 일반 컴파일러로 HIP 헤더를 쓸 땐 `__HIP_PLATFORM_AMD__`를 정의한다(`hipconfig --cpp_config`가 플래그 제공).
7. **빌드**: 장치 코드는 `hipcc` 또는 `amdclang++`로, 대상 GPU 아키텍처를 지정한다.
8. **워프 크기 가정 수정**: 32나 64를 하드코딩하지 말고 장치 코드에서 `warpSize`를 쓴다. CDNA는 64, RDNA는 32다. GCN/CDNA에서는 64비트 레인 마스크가 필요하다([CDNA 아키텍처](#cdna-architecture)).
9. **런치 바운드 변환**: `MIN_BLOCKS_PER_MULTIPROCESSOR`를 CU 모드(CDNA) 또는 WGP 모드(RDNA)의 실행 유닛당 워프 수로 옮긴다. `--maxregcount`는 amdclang++에서 지원되지 않아 제거한다.
10. **라이브러리 선택**: AMD에서는 `roc*` 라이브러리를 우선 고려(예: hipSPARSE보다 rocSPARSE). 대응 목록은 HIPIFY 지원 API 표 확인([hipBLAS](#hipblas)).
11. **자주 막히는 곳**: 중첩 헤더·매크로를 HIPIFY가 놓칠 수 있음, `cuda_runtime.h`와 `hip_runtime.h`의 내용 차이, HIP-Clang은 기본 헤더를 포함하지 않아 명시적 include 필요, 메모리 종류 열거형 값이 달라 명시 매핑 필요, `hipModuleLoadDataEx`의 JIT 옵션은 무시.
12. **테스트**: 변환한 부분마다 검증하고 AMD 하드웨어에서 기능별 경로까지 확인한다.

## 그림으로 보기
```mermaid
flowchart LR
    A["동작하는 CUDA 빌드"] --> B["스캔<br/>hipexamine"]
    B --> C["변환<br/>hipify"]
    C --> D["API·매크로 정리"]
    D --> E["hipcc로 빌드"]
    E --> F["워프 크기·성능 조정"]
    F --> G["테스트·검증"]
```

```mermaid
flowchart TB
    W["워프 크기 32 가정"] --> X["AMD CDNA는 64"]
    X --> Y["warpSize 사용·64비트 마스크"]
```

## 예시
- `hipify-perl --inplace kernel.cu` → `hipcc kernel.cu -o kernel` → 작은 입력으로 CUDA 결과와 수치 비교.
- 체크리스트: 워프 기반 리덕션(`__shfl_down_sync` 류)이 64레인에서도 맞는가, 공유 메모리 크기 가정이 맞는가.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 이식(porting) | 소스를 HIP으로 옮기는 작업 전체 |
| [HIPIFY](#hipify) | 변환 도구, 이식의 1단계 |
| 성능 튜닝 | 이식 후 AMD용 최적화 |
| 바이너리 호환 계층 | 소스 변경 없이 CUDA 바이너리 실행(다른 접근) |

## 더 읽을거리
- [HIP 이식 가이드](https://rocm.docs.amd.com/projects/HIP/en/latest/how-to/hip_porting_guide.html) — 단계와 함정(직접 읽음)
- [HIPIFY 문서](https://rocm.docs.amd.com/projects/HIPIFY/en/latest/) — 변환 도구(직접 읽음)
