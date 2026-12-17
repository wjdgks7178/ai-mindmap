# Liger Kernel

> LinkedIn이 공개한 **LLM 학습용 Triton GPU 커널 모음**(BSD-2). RMSNorm·RoPE·SwiGLU·교차 엔트로피 같은 연산을 융합해 **학습 메모리를 줄이고 처리량을 높인다.** 모델 코드는 거의 그대로 두고 한 줄로 끼운다.

## 쉽게 말하면
요리에서 재료를 썰고, 접시에 옮기고, 다시 꺼내 볶는 단계를 매번 냉장고(GPU 메모리)에 넣었다 빼면 느리고 자리를 차지한다. 썰자마자 바로 볶도록 **작업을 이어 붙이면** 냉장고를 덜 쓴다. 이것이 커널 융합이다.

## 자세히
(GitHub linkedin/Liger-Kernel README, 2026-12-17 직접 읽음)
- **주장하는 효과(프로젝트 측 수치)**: 다중 GPU 학습 처리량 약 **+20%**, 메모리 약 **−60%**. LLaMA 3-8B(배치 8, bf16, AdamW, 그래디언트 체크포인팅, FSDP1, A100 8장)에서 Hugging Face 기본 구현은 컨텍스트 4K에서 메모리 부족인데 Liger를 쓰면 16K까지 간다고 한다. DPO·ORPO·SimPO·KTO·GRPO 같은 후속 학습(post-training) 손실 커널은 메모리를 **최대 80%** 줄인다고 주장. (직접 재현하지 않은 벤더 수치)
- **포함 커널**: RMSNorm, RoPE, SwiGLU, CrossEntropy, **FusedLinearCrossEntropy**(마지막 선형층과 손실을 융합), 정렬·증류용 손실.
- **왜 교차 엔트로피가 큰가(직접 계산)**: 어휘 크기가 128,256인 모델에서 토큰 32,768개(8×4K)의 로짓은 bf16으로 약 **7.8 GiB**, 8×16K면 약 **31 GiB**다. 손실 계산용 로짓을 통째로 만들지 않고 융합·청크로 처리하면 이 큰 임시 텐서를 피한다 → [청크 교차 엔트로피](#chunked-cross-entropy).
- **사용법**: ① `AutoLigerKernelForCausalLM`으로 모델 로드 ② `apply_liger_kernel_to_llama()`처럼 모델 생성 전에 패치(커널별 on/off 가능) ③ 자작 모델에는 `LigerFusedLinearCrossEntropyLoss` 등 모듈을 직접 import. 설치 `pip install liger-kernel`, torch 2.1.2+·triton 2.3.1+(CUDA), ROCm·Ascend NPU 등도 명시.
- **연동**: Flash Attention, FSDP, DeepSpeed와 함께 쓰이고 Axolotl·LLaMA-Factory·TRL SFTTrainer·Hugging Face Trainer·SWIFT·oumi가 통합. Llama·Mistral·Qwen·Gemma·Phi3·Mixtral·DeepSeek 등을 지원.
- 해석: 파인튜닝 단계에서 **같은 GPU에 더 긴 컨텍스트·큰 배치**를 올리는 용도로 효과가 크다. 추론 전용 서비스에는 해당 없음.

## 그림으로 보기
```mermaid
flowchart LR
    A["은닉 상태"] --> B["선형층: 로짓 N×V 생성"] --> C["교차 엔트로피"]
    A2["은닉 상태"] --> F["융합 커널: 청크씩 계산하며 손실까지"]
```
```mermaid
flowchart TD
    M["Liger 적용"] --> K1["RMSNorm 융합"]
    M --> K2["RoPE 융합"]
    M --> K3["SwiGLU 융합"]
    M --> K4["FusedLinearCrossEntropy"]
    K4 --> R["메모리 절감·긴 컨텍스트"]
```

## 예시
```python
from liger_kernel.transformers import apply_liger_kernel_to_llama
apply_liger_kernel_to_llama()          # 모델 생성 전에 호출
model = AutoModelForCausalLM.from_pretrained("meta-llama/Llama-3.1-8B")
```
TRL의 SFT 학습에서 OOM이 날 때 먼저 켜 보는 옵션 중 하나(프로젝트 안내 기준).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [Flash Attention](#flash-attention) | 어텐션 연산 최적화. Liger는 정규화·손실 등 나머지 연산 |
| [청크 교차 엔트로피](#chunked-cross-entropy) | Liger 안의 핵심 아이디어 |
| [혼합 정밀도 학습](#mixed-precision-training) | 숫자 형식을 줄임. Liger는 연산을 합침 |
| [커널 융합](#kernel-fusion) | 상위 개념 |

## 더 읽을거리
- [linkedin/Liger-Kernel (GitHub)](https://github.com/linkedin/Liger-Kernel) — 수치·사용법·연동 목록(직접 읽음).
