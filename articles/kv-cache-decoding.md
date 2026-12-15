# KV 캐시와 디코딩

> KV 캐시는 LLM이 글을 한 토큰씩 생성할 때 **이미 계산한 모든 이전 토큰의 키(K)와 값(V)을 저장해 두고 재사용**해, 매번 처음부터 다시 계산하지 않게 하는 기법이다. 속도를 얻는 대신 GPU 메모리를 크게 쓴다.

## 쉽게 말하면
책을 한 줄씩 이어서 쓰는 작가가 있다고 하자. 새 줄을 쓸 때마다 앞의 모든 줄을 처음부터 다시 읽으면 느리다. 그래서 앞 줄의 핵심 메모(K, V)를 책상 옆에 쌓아 두고, 새 줄은 메모만 훑으며 쓴다. 메모가 쌓일수록 책상(메모리)이 비좁아진다.

## 자세히
- **두 단계**(Together AI 설명): 
  1. **프리필(prefill)**: 입력 프롬프트 전체의 K·V를 한 번에 계산해 캐시에 채운다. 병렬 계산이라 연산 중심이다.
  2. **디코드(decode)**: 토큰 하나씩 생성한다. 새 토큰의 Q·K·V만 계산하고 K·V를 캐시에 덧붙인 뒤, 캐시 전체와 어텐션한다. 매 단계 캐시 전체를 읽으므로 메모리 대역폭이 병목이 되기 쉽다(이 마지막 문장은 일반 지식).
- **크기 공식**: 토큰당 바이트 = 2(K와 V) × 층 수 × **KV 헤드 수** × head_dim × 원소 바이트. 전체 = 토큰당 바이트 × 시퀀스 길이 × 배치. BF16/FP16은 2바이트, FP8은 1바이트.
- **계산 예**(출처 예시를 직접 재계산): Llama-3 70B(80층, KV 헤드 8, head_dim 128, BF16)는 토큰당 327,680바이트(약 320KB). 128K 토큰이면 약 42.9GB다. 질의 헤드가 아닌 KV 헤드 수로 계산한다는 점이 중요하다([GQA](#grouped-query-attention) 덕분에 64개 대신 8개).
- **줄이는 방법**: GQA/MQA로 KV 헤드 축소, FP8 등 양자화, [PagedAttention](#paged-attention)으로 메모리 단편화 감소, [프리픽스 캐싱](#prefix-caching)으로 같은 앞부분 재사용, 오래된 토큰 제거(eviction).
- 한 서베이는 "KV 캐시가 새로운 메모리 벽"이라고 평한다(arXiv 2609.30854 제목; 본문은 확인하지 않음).

## 그림으로 보기
```mermaid
sequenceDiagram
  participant U as 사용자
  participant M as 모델
  participant C as KV 캐시
  U->>M: 프롬프트 입력
  M->>C: 프리필: 모든 토큰의 K,V 저장
  loop 토큰마다
    M->>C: 새 토큰 K,V 추가
    C-->>M: 전체 K,V 읽기
    M-->>U: 다음 토큰 출력
  end
```
```mermaid
flowchart LR
  A["메모리 = 2×층×KV헤드×head_dim×바이트"] --> B["× 시퀀스 길이"]
  B --> C["× 동시 사용자 수"]
  C --> D["GPU 메모리 한계"]
```

## 예시
- 긴 챗봇 대화를 이어 갈수록 응답 속도(첫 토큰 이후)가 느려지거나 동시 접속자를 덜 받는 이유가 캐시 증가다.
- 같은 시스템 프롬프트를 쓰는 요청이 많으면 그 부분의 K·V를 공유해 프리필 비용을 아낀다(프리픽스 캐싱).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| KV 캐시 | 이전 토큰의 K·V 저장, 생성 속도를 높임 |
| [프리픽스 캐싱](#prefix-caching) | 요청 간에 같은 앞부분의 캐시를 공유 |
| [PagedAttention](#paged-attention) | KV 캐시를 블록 단위로 관리해 낭비 감소 |
| [GQA](#grouped-query-attention) | KV 헤드 수를 줄여 캐시 크기 자체를 감소 |
| [자기회귀 생성](#autoregressive-generation) | 토큰을 하나씩 생성하는 방식, 캐시가 필요한 이유 |

## 더 읽을거리
- [KV cache explained: memory math, GQA, and PagedAttention (Together AI)](https://www.together.ai/blog/kv-cache) — 프리필·디코드와 메모리 계산.
- [Mastering LLM Techniques: Inference Optimization (NVIDIA)](https://developer.nvidia.com/blog/mastering-llm-techniques-inference-optimization/) — 캐시 크기 공식.
- [KV Cache Memory Scaling Mechanics](https://apxml.com/courses/designing-and-sizing-production-llm-infrastructure/chapter-3-inference-dynamics-attention/kv-cache-memory-scaling) — 규모별 메모리.
