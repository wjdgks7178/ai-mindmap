# 양자화 옵티마이저

> Adam 같은 옵티마이저가 파라미터마다 들고 있는 **상태(모멘텀·분산)를 32비트 대신 8비트로 저장**해 학습 메모리를 줄이는 기법. bitsandbytes 라이브러리의 `Adam8bit`가 대표적이며, 상태 메모리가 파라미터당 8바이트에서 2바이트로 준다.

## 쉽게 말하면
일기장(옵티마이저 상태)에 소수점 이하 자리까지 정밀하게 적던 것을 "대략 이 정도"라는 눈금 체계로 압축해 쓰는 것이다. 기록 공간이 4분의 1로 줄지만, 학습에 필요한 방향 정보는 대부분 보존된다.

## 자세히
(bitsandbytes 공식 문서 "8-bit optimizers"와 Hugging Face "GPU memory usage"를 2026-12-14에 읽었다.)
- **원리**: Adam은 파라미터마다 fp32 모멘텀 4바이트 + 분산 4바이트 = 8바이트를 저장한다([18바이트 규칙](#eighteen-byte-rule)). 8비트 옵티마이저는 이 상태를 8비트로 저장해 파라미터당 **2바이트**로 줄인다(HF 문서).
- **주장(bitsandbytes 문서)**: 대형 모델을 표준 32비트 옵티마이저와 **정확도 손실 없이 GPU 메모리 75% 적게** 파인튜닝할 수 있고, 하이퍼파라미터 튜닝이 필요 없다. "4배 빠르다"는 표현도 있으나 이는 문서의 주장이며 환경에 따라 다를 수 있다.
- **쓰는 법**: 일반 옵티마이저의 대체품이라 같은 인자를 받는다.
  ```python
  import bitsandbytes as bnb
  adam = bnb.optim.Adam8bit(model.parameters(), lr=1e-4)
  ```
  NLP 모델은 안정성을 위해 `torch.nn.Embedding` 대신 `bnb.nn.StableEmbedding` 사용을 권한다.
- **작은 텐서는 32비트 유지**: 원소 4096개 미만인 파라미터는 메모리 절감이 작고 편향·정규화 파라미터처럼 정밀도가 필요해 32비트로 남긴다. `min_8bit_size`로 바꿀 수 있다(4096의 배수 권장).
- **일부만 32비트로**: `GlobalOptimManager`로 불안정한 층만 `optim_bits=32`로 덮어쓸 수 있다.
- **한계**: 줄어드는 것은 **파라미터 수에 비례하는** 옵티마이저 상태뿐이다. 활성값이 큰 모델(예: 합성곱 신경망)은 이득이 작다. 가중치·그래디언트는 그대로다.

## 그림으로 보기
```mermaid
flowchart LR
  A["Adam 32비트<br/>상태 8B/파라미터"] --> B["Adam8bit<br/>상태 2B/파라미터"]
  B --> C["메모리 약 75% 절감 (상태 부분)"]
```
```mermaid
flowchart TD
  P["파라미터"] --> Q{"원소 4096개 미만?"}
  Q -- "예" --> F["32비트 유지"]
  Q -- "아니오" --> E["8비트 상태 저장"]
```

## 예시
- 7B 모델의 옵티마이저 상태: 32비트면 약 56GB, 8비트면 약 14GB(7×8, 7×2; 이 지도의 계산). 전체 파인튜닝이 아직 단일 GPU에는 크지만 [분산 설정](#zero-optimizer)과 함께 부담이 줄어든다.
- 교육 소재: "메모리를 줄이는 세 가지 길 — 정밀도, 옵티마이저, 활성값"으로 분류해 소개.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 양자화 옵티마이저 | 학습용 **옵티마이저 상태**를 줄임 |
| [양자화(추론용)](#quantization) | 가중치를 낮은 비트로 저장해 추론·서빙 메모리를 줄임 |
| [QLoRA](#qlora) | 4비트 가중치 + LoRA + 페이징 옵티마이저의 조합 |
| [LoRA](#lora) | 학습 파라미터 수 자체를 줄임 |

## 더 읽을거리
- [8-bit optimizers (bitsandbytes)](https://huggingface.co/docs/bitsandbytes/main/en/optimizers) — 사용법·min_8bit_size·덮어쓰기(직접 읽음).
- [GPU memory usage (Hugging Face)](https://huggingface.co/docs/transformers/model_memory_anatomy) — 옵티마이저 8B → 2B 설명(직접 읽음).
