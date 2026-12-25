# KV 헤드 설정 읽기

> 모델 설정 파일의 `num_attention_heads`와 `num_key_value_heads`를 비교하면 그 모델이 멀티헤드(MHA)인지, 그룹 쿼리(GQA)인지, 멀티쿼리(MQA)인지 알 수 있다.

## 쉽게 말하면
식당 명세서에서 "주방장 32명, 재료 창고 8개"라고 적혀 있으면 4명이 창고 하나를 같이 쓰는 구조(GQA)임을 읽어 낼 수 있는 것처럼, 두 숫자의 비율이 구조를 알려 준다.

## 자세히
(MQA arXiv 1911.02150, GQA arXiv 2305.13245 초록 직접 확인 2026-12. 설정 필드 이름은 Hugging Face transformers의 일반 관행이며 이번 실행에서 문서를 열지는 못했고 모델마다 다를 수 있다.)
- **판별 규칙**(쿼리 헤드 수 = `num_attention_heads`, K·V 헤드 수 = `num_key_value_heads`):
  - 두 값이 **같다** → 표준 멀티헤드(MHA).
  - K·V 헤드가 **1** → 멀티쿼리(MQA): 모든 헤드가 K·V 하나 공유.
  - K·V 헤드가 1보다 크고 쿼리 헤드보다 **작다** → GQA. 쿼리 헤드 ÷ K·V 헤드 = 한 K·V를 공유하는 쿼리 수(그룹 크기).
  - `num_key_value_heads` 항목이 없으면 MHA로 간주하는 모델이 많다(모델 문서 확인).
- **KV 캐시 크기 어림**: 토큰당 KV 캐시 = 2(K와 V) × 층 수 × K·V 헤드 수 × 헤드 차원 × 바이트. 같은 모델에서 K·V 헤드 수가 32 → 8이면 캐시가 1/4. 예: 32층, 헤드 차원 128, fp16(2바이트): K·V 헤드 8개면 토큰당 `2×32×8×128×2 = 131,072바이트(128KB)`, 32개면 512KB(이 지도의 산술).
- **왜 중요한가**: 긴 문맥·동시 요청이 많을수록 KV 캐시가 GPU 메모리를 지배한다. GQA 모델은 같은 하드웨어에서 더 많은 요청을 처리한다.
- **논문 근거**: MQA는 K·V를 하나만 두어 디코딩을 빠르게 하되 품질 손실이 있고, GQA는 그 중간 개수로 품질은 MHA에 가깝고 속도는 MQA에 가깝다(두 논문 초록).

## 그림으로 보기
```mermaid
flowchart TD
  C["config: attention_heads, key_value_heads"] --> Q{"비교"}
  Q -->|"같음"| M["MHA"]
  Q -->|"K·V = 1"| A["MQA"]
  Q -->|"그 사이"| G["GQA<br/>그룹 크기 = 쿼리÷KV"]
```

## 예시
```python
cfg = AutoConfig.from_pretrained("모델 이름")
q, kv = cfg.num_attention_heads, getattr(cfg, "num_key_value_heads", cfg.num_attention_heads)
kind = "MHA" if q == kv else ("MQA" if kv == 1 else f"GQA(그룹 {q//kv})")
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 쿼리 헤드 수 | 어텐션의 질의 병렬 수 |
| K·V 헤드 수 | 키·값을 만드는 헤드 수(캐시 크기 결정) |
| [GQA](#grouped-query-attention) | K·V 헤드를 쿼리보다 적게 |
| 은닉 차원 | 모델 폭. 헤드 수와 별개 |

## 더 읽을거리
- [GQA (arXiv 2305.13245)](https://arxiv.org/abs/2305.13245) — 중간 개수 K·V 헤드(초록 직접 읽음).
- [Multi-Query Attention (arXiv 1911.02150)](https://arxiv.org/abs/1911.02150) — K·V 하나 공유(초록 직접 읽음).
