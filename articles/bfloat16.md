# bfloat16

> 부호 1비트, 지수 8비트, 가수 7비트로 이루어진 16비트 부동소수점 형식. fp32와 같은 지수 폭을 가져 표현 범위가 같고, 정밀도는 낮춰 신경망 학습에 쓰기 좋다(Google Brain이 TPU v2, 2017용으로 개발).

## 쉽게 말하면
자를 만든다고 하자. 눈금(정밀도)은 성기게 하되 자 길이(범위)는 줄이지 않는 선택이다. 신경망은 "대략 얼마나 큰 수인가"에 민감하고 "소수점 몇째 자리까지"에는 둔감하다는 점을 이용했다.

## 자세히
- **비트 배치**: bfloat16은 1(부호)+8(지수)+7(가수). fp32는 1+8+23, fp16은 1+5+10이다. 지수가 fp32와 같아 범위가 약 10^-38~3×10^38로 같고, fp16은 범위가 훨씬 좁다.
- **정밀도**: 유효 숫자 약 2~3자리. 정수 계산에는 맞지 않는다.
- **학습에 유리한 이유**: fp16은 범위가 좁아 보통 손실 스케일링([loss-scaling](#loss-scaling))이 필요하지만, bfloat16은 오버플로·언더플로 동작이 fp32와 같아 코드 변경 없이 쓰기 쉽다(Google 설명). 단, 비정규 수는 0으로 처리한다.
- **혼합 정밀도**: TPU의 MXU([mxu](#mxu))는 곱셈은 bfloat16, 누적은 32비트로 한다. Google은 가중치·기울기는 fp32로 두고 활성값만 bfloat16으로 바꾸길 권한다.
- **하드웨어 이득**: 곱셈기 면적은 가수 폭의 제곱에 비례해 fp16 곱셈기의 약 절반, fp32의 8분의 1이다. 메모리도 절반이다. Google은 참조 모델에서 4~47%(기하평균 13.9%) 속도 향상을 보고했다(제조사 수치).
- **지원 범위**: Google TPU, NVIDIA GPU, Intel Xeon(AVX-512 BF16), AMD, AWS Trainium·Inferentia, ARMv8.6-A, Apple M2 이후 등. PyTorch·TensorFlow에서 쓸 수 있다.

## 그림으로 보기
```mermaid
flowchart LR
    F32["fp32: 부호1 지수8 가수23"] --> BF["bfloat16: 부호1 지수8 가수7"]
    F32 --> F16["fp16: 부호1 지수5 가수10"]
    BF --> R1["범위 fp32와 같음 · 정밀도 낮음"]
    F16 --> R2["정밀도 높음 · 범위 좁음"]
```

```mermaid
flowchart LR
    A["활성값 bfloat16"] --> M["곱셈 bfloat16"] --> S["누적 fp32"] --> W["가중치 갱신 fp32"]
```

## 예시
- PyTorch에서 `torch.autocast("cuda", dtype=torch.bfloat16)`로 순전파를 bfloat16으로 돌린다.
- 교육: 같은 3.14159를 세 형식으로 저장하면 얼마나 달라지는지, 10^30을 fp16이 담을 수 없는 이유를 비교한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| bfloat16 | 범위 넓고 정밀도 낮음, 학습용 |
| fp16 | 정밀도 높고 범위 좁음, 손실 스케일링 필요 |
| fp32 | 기준 형식, 메모리 2배 |
| [양자화](#quantization) | 주로 추론용 정수·저비트 변환 |
| [8비트 정수 추론](#int8-inference) | 정수 형식으로 추론만 |
| [혼합 정밀도 학습](#mixed-precision-training) | bfloat16을 쓰는 대표 방법 |

## 더 읽을거리
- [bfloat16 floating-point format (Wikipedia)](https://en.wikipedia.org/wiki/Bfloat16_floating-point_format) — 비트 배치·지원 하드웨어·한계.
- [BFloat16: the secret to high performance on Cloud TPUs (Google Cloud)](https://cloud.google.com/blog/products/ai-machine-learning/bfloat16-the-secret-to-high-performance-on-cloud-tpus) — 설계 이유와 혼합 정밀도(2019 글).
