# FP16·BF16 정밀도

> FP16과 BF16은 둘 다 16비트 부동소수점이지만 비트를 나누는 방식이 다르다. FP16은 **정밀도(가수 10비트)**, BF16은 **표현 범위(지수 8비트, FP32와 같음)**를 택했다. 어느 쪽이든 가수 비트가 적어 덧셈 순서에 따른 오차가 커진다.

## 쉽게 말하면
자의 눈금으로 비유하면, FP16은 짧지만 눈금이 촘촘한 자, BF16은 아주 길지만 눈금이 성긴 자다. 아주 큰 수와 아주 작은 수를 함께 다루는 학습에서는 긴 자(BF16)가 덜 터진다. 대신 미세한 차이는 놓친다. 그리고 눈금이 성긴 자로 여러 번 더하면 어떤 순서로 더했는지에 따라 합이 달라진다.

## 자세히
- **FP16**: 부호 1 + 지수 5 + 가수 10비트. 최대 약 65,504, 십진 약 3자리 정밀도. 작은 기울기가 0으로 사라지는 언더플로가 잦아 **손실 스케일링**(손실에 큰 상수를 곱해 역전파한 뒤 다시 나눔)이 필요하다.
- **BF16**: 부호 1 + 지수 8 + 가수 7비트. 범위는 FP32와 같은 약 1e-38~3.4e38이라 보통 손실 스케일링이 필요 없다. 정밀도는 더 낮아 양자화 잡음이 약간 더 크다(검색으로 확인한 여러 가이드의 공통 서술).
- **혼합 정밀도**: 대부분의 가이드는 두 형식 모두 FP32 마스터 가중치를 함께 쓰라고 권한다. 한 소스는 GPT-2 사전학습에서 순수 BF16이면 약 10% 실행이 발산했다고 보고하나 단일 2차 출처다.
- **비결합성과의 관계**: 부동소수점 덧셈은 결합법칙이 성립하지 않는다. Thinking Machines의 글은 `(0.1 + 1e20) - 1e20 = 0`이지만 `0.1 + (1e20 - 1e20) = 0.1`임을 예로 든다. 가수가 적을수록 매 덧셈의 반올림이 커서 순서가 더 중요하다(글의 설명). 그 글은 fp16과 bf16을 직접 비교하지는 않았다.
- 추론에서도 BF16이 기본인 서비스가 많으며, 같은 질문에 다른 답이 나오는 비결정성의 배경에 이 정밀도가 있다([배치 불변 커널](#batch-invariant-kernels) 참고).

## 그림으로 보기
```mermaid
flowchart LR
  F32["FP32: 지수 8 + 가수 23"] --> B["BF16: 지수 8 + 가수 7<br/>범위 유지, 정밀도 낮춤"]
  F32 --> H["FP16: 지수 5 + 가수 10<br/>범위 좁고 정밀도 조금 높음"]
```
```mermaid
flowchart TD
  H1["FP16"] --> L["언더플로 위험"]
  L --> S["손실 스케일링 필요"]
  B1["BF16"] --> N["범위 넓음"]
  N --> S2["스케일링 보통 불필요"]
  B1 --> P["정밀도 낮아 합산 순서 영향 큼"]
```

## 예시
```python
# 파이토치: bf16 자동 혼합 정밀도
with torch.autocast("cuda", dtype=torch.bfloat16):
    loss = model(x).loss
```
- 같은 모델을 `torch.float16`으로 올렸더니 NaN이 나오면 범위 문제일 수 있고, bf16으로 바꾸면 해결되는 경우가 흔하다(일반 경험).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| FP16 | 가수 10비트, 범위 좁음, 손실 스케일링 필요 |
| BF16 | 가수 7비트, 범위 FP32와 동일 |
| FP32 | 기준 정밀도, 마스터 가중치 보관용 |
| [양자화](#quantization) | 정수·FP8 등 더 낮은 비트로 줄이는 압축 |

## 더 읽을거리
- [Defeating Nondeterminism in LLM Inference (Thinking Machines)](https://thinkingmachines.ai/blog/defeating-nondeterminism-in-llm-inference/) — 비결합성 예시와 영향.
- [BF16 vs FP16 vs FP8 mixed precision guide (RunPod)](https://www.runpod.io/articles/guides/fp16-bf16-fp8-mixed-precision-speed-up-my-model-training) — 형식 비교.
- [Mixed-precision training (ZeroEntropy)](https://zeroentropy.dev/concepts/mixed-precision-training/) — FP32 마스터 가중치 설명.
