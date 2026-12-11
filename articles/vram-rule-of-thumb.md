# VRAM 어림 규칙

> 모델을 GPU에 올리는 데 필요한 메모리를 **파라미터 수 × 바이트/파라미터**로 어림하고, 추론 땐 약 20%, 학습(Adam) 땐 약 4배를 더 잡는 계산법.

## 쉽게 말하면
이삿짐 트럭 크기를 정할 때 "짐 부피 × 1.2"로 여유를 두는 것과 같다. 모델 가중치가 짐이고, 정밀도(숫자 하나를 몇 바이트로 적느냐)가 포장 방식이다. 같은 짐도 압축 포장(4비트)하면 트럭이 4분의 1로 줄어든다.

## 자세히
- **기본식**: 가중치 메모리(GB) ≈ 파라미터 수(십억) × 바이트. float32=4, float16·bf16=2, int8=1, int4=0.5. 그래서 "X B 모델은 bf16에서 약 2×X GB"가 가장 흔한 어림이다. 7B → 약 14GB, 70B → 약 140GB, 4비트 70B → 약 35GB.
- **Hugging Face Accelerate 문서의 실측**: `bert-base-cased`는 float32 총 418MB, float16 207MB, int8 103MB, int4 52MB. 실제 CUDA 로드는 413.68MB로 계산(413.18MB)과 몇 % 이내. `idefics-80b-instruct`는 float16 148.6GB, int4 37.1GB.
- **추론 오버헤드**: 로드 크기에 더해 최대 약 20% 추가(EleutherAI Transformer Math 인용). KV 캐시는 컨텍스트가 길수록 더 커진다.
- **학습 오버헤드**: Accelerate 표의 "Training using Adam"은 대략 가중치의 4배(float32 bert-base 1.61GB ≈ 418MB×4) — 가중치·그래디언트·Adam 두 모멘트. 활성화 메모리는 별도.
- **오차 요인**: MoE는 총 파라미터 기준([총 vs 활성](#moe-total-vs-active-params)), 혼합 정밀도 체크포인트, 양자화 메타데이터, 배치·시퀀스 길이, 프레임워크 버퍼.
- **도구**: `accelerate estimate-memory <모델>`은 모델을 `meta` 디바이스에 올려 가중치를 내려받지 않고 계산한다(80B 모델도 가능). 이 계산은 "로드"만 반영하고 추론 전체가 아니다.

## 그림으로 보기
```mermaid
flowchart LR
    P["파라미터 수 X B"] --> W["× 바이트<br/>bf16 2 / int8 1 / int4 0.5"]
    W --> L["가중치 메모리"]
    L --> I["추론: +약 20%<br/>+KV 캐시"]
    L --> T["학습 Adam: 약 ×4<br/>+활성화"]
```

## 예시
```bash
accelerate estimate-memory bert-base-cased --dtypes float32 float16
```
"24GB GPU에 13B bf16 모델이 들어가나?" → 13×2=26GB로 안 들어감 → 8비트(13GB)나 4비트(약 6.5GB)로 양자화하거나 `device_map="auto"`로 분할.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 모델 파일 크기 | 디스크 크기. 포맷·샤딩에 따라 VRAM과 약간 다름 |
| 로드 메모리 | 가중치만. 추론은 +20%·KV 캐시 |
| [총 vs 활성 파라미터](#moe-total-vs-active-params) | MoE는 메모리가 총 파라미터를 따름 |
| [device_map auto](#device-map-auto) | 안 들어갈 때 여러 장치로 나눔 |

## 더 읽을거리
- [Accelerate: Model memory estimator](https://huggingface.co/docs/accelerate/usage_guides/model_size_estimator) — 표와 20% 언급, CLI(열어서 읽음)
- [EleutherAI: Transformer Math 101](https://blog.eleuther.ai/transformer-math/) — 20% 근거 출처(위 문서가 인용, 직접 열진 않음)
