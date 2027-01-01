# hipBLAS

> AMD ROCm의 BLAS(기초 선형대수 서브루틴) "중개(marshaling) 라이브러리". 프로그램은 hipBLAS 한 가지 API만 호출하고, 실제 계산은 AMD에서는 rocBLAS, NVIDIA에서는 cuBLAS라는 백엔드가 맡는다. cuBLAS·rocBLAS-v2와 호환되는 인터페이스다.

## 쉽게 말하면
해외 여행용 **멀티 어댑터**다. 콘센트 모양(GPU 벤더)이 나라마다 달라도 내 기기(프로그램)는 어댑터 하나만 꽂으면 된다. 어댑터가 안에서 알아서 현지 규격(rocBLAS 또는 cuBLAS)에 맞춰 준다. 그래서 같은 소스 코드가 AMD와 NVIDIA 양쪽에서 빌드된다.

## 자세히
(AMD ROCm hipBLAS 공식 문서 기준)
- **정의**: "여러 백엔드를 지원하는 BLAS 중개 라이브러리". 애플리케이션과 실제 계산을 하는 BLAS 라이브러리 사이에서 입력을 넘기고 결과를 돌려준다. 클라이언트 코드 변경 없이 백엔드를 바꿀 수 있다.
- **백엔드**: AMD GPU에서는 **rocBLAS**, NVIDIA GPU에서는 **cuBLAS**. cuBLAS 백엔드가 지원하지 않는 일부 함수는 `HIPBLAS_STATUS_NOT_SUPPORTED`를 반환한다.
- **호환성**: 인터페이스는 rocBLAS와 cuBLAS-v2 API와 호환되도록 설계됐다. 그래서 [HIPIFY](#hipify)가 cuBLAS 호출을 hipBLAS 호출로 치환하면 구조가 대체로 유지된다(예: `cublasSgemm` → `hipblasSgemm`, 일반적 대응 예).
- **이름 규칙**: 함수명에서 대문자는 행렬(예: GEMM, C = A·B), 소문자는 벡터(예: GEMV, y = A·x)를 뜻한다. 정밀도 접두사 S·D·C·Z(단정밀도·배정밀도·복소·배정밀도 복소)가 붙는다.
- **포인터 모드**: alpha·beta 같은 스칼라가 호스트 메모리에 있는지 장치 메모리에 있는지를 `hipblasPointerMode_t`(`HIPBLAS_POINTER_MODE_HOST` / `_DEVICE`)로 지정한다.
- **전형적 호출 흐름**: `hipblasCreate`로 핸들 생성 → GPU 메모리에 행렬 할당·복사 → `hipblasSgemm` 등 호출 → `hipblasDestroy`(일반 패턴; 정확한 시그니처는 공식 API 문서 확인).
- **AI와의 관계**: 신경망의 완전연결층·어텐션은 결국 GEMM이므로 BLAS 성능이 학습·추론 속도를 좌우한다. 딥러닝 프레임워크는 보통 더 직접적인 hipBLASLt·rocBLAS를 쓰기도 한다(이 글에서 hipBLASLt는 확인하지 못함).
- **저장소**: ROCm 6.4.3 이하는 ROCm/hipBLAS, 이후는 ROCm/rocm-libraries 안에서 관리된다.

## 그림으로 보기
```mermaid
flowchart LR
    APP["내 프로그램<br/>hipblasSgemm 호출"] --> H["hipBLAS<br/>중개 계층"]
    H --> R["rocBLAS<br/>AMD GPU"]
    H --> C["cuBLAS<br/>NVIDIA GPU"]
```

```mermaid
flowchart TB
    CU["CUDA 코드<br/>cublasSgemm"] -->|"HIPIFY"| HB["hipblasSgemm"]
    HB --> B1["AMD: rocBLAS"]
    HB --> B2["NVIDIA: cuBLAS"]
```

## 예시
- 행렬 곱 C = αAB + βC(SGEMM)을 AMD·NVIDIA 양쪽에서 한 코드로 실행.
- 교육 소재: "벤더 중립 라이브러리가 종속성을 줄이는 방법" 예시.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| hipBLAS | 중개 계층, 백엔드를 고름 |
| rocBLAS | AMD용 구현 |
| cuBLAS | NVIDIA용 구현 |
| [HIPIFY](#hipify) | 소스 코드를 변환하는 도구 |

## 더 읽을거리
- [hipBLAS 문서](https://rocm.docs.amd.com/projects/hipBLAS/en/latest/) — 개요와 백엔드(직접 읽음)
- [hipBLAS API 함수 목록](https://rocm.docs.amd.com/projects/hipBLAS/en/latest/reference/hipblas-api-functions.html) — 이름 규칙·포인터 모드(일부 읽음)
