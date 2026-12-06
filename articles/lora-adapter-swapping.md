# LoRA 교체 운영

> 기반 모델 하나를 GPU에 올려 두고, 작은 LoRA 어댑터만 요청마다 바꿔 끼워 여러 용도의 모델을 한 서버로 서비스하는 운영 방식.

## 쉽게 말하면
본체는 하나인 전동 드릴에 여러 드릴 비트를 갈아 끼우는 것과 같다. 용도(고객사별 말투, SQL 생성, 번역)마다 드릴 전체를 사지 않고 비트(어댑터)만 수십 MB 단위로 교체한다.

## 자세히
- **왜 가능한가**: [LoRA](#lora)는 기반 가중치를 고정하고 저순위 행렬만 학습하므로 어댑터가 작다. 기반 모델 복사본을 여러 개 띄울 필요가 없다.
- **vLLM 방식**: `--enable-lora`로 켜고 `--lora-modules 이름=경로`로 어댑터를 등록한다. 요청의 `model` 필드에 어댑터 이름을 쓰면 그 어댑터로, 기반 모델 이름을 쓰면 기본 모델로 응답한다. `max_loras`, `max_lora_rank`, `max_cpu_loras`는 서버 전체 설정이다.
- **런타임 교체**: 환경변수 `VLLM_ALLOW_RUNTIME_LORA_UPDATING=True`이면 `/v1/load_lora_adapter`, `/v1/unload_lora_adapter` 호출로 재시작 없이 넣고 뺄 수 있다. `load_inplace`로 같은 이름에 새 가중치를 덮을 수 있다. 문서는 격리된 신뢰 환경에서만 쓰라고 경고한다.
- **대규모 연구 S-LoRA**(arXiv 2311.03285): 모든 어댑터를 CPU 메모리에 두고 실행 중인 쿼리가 쓰는 것만 GPU로 올린다. Unified Paging으로 어댑터와 KV 캐시를 한 풀에서 관리하며, 논문은 수천 개 어댑터를 서비스하고 PEFT·vLLM 대비 최대 4배 처리량을 보고한다(논문 주장).
- **주의**: 어댑터마다 순위(rank)가 다르면 메모리 단편화가 생기고, 어댑터가 많으면 배치 효율이 떨어진다.

## 그림으로 보기
```mermaid
flowchart LR
    R1["요청 A: sql-lora"] --> S["추론 서버"]
    R2["요청 B: 기본 모델"] --> S
    R3["요청 C: tone-lora"] --> S
    S --> B["기반 모델 하나 GPU 상주"]
    A1["어댑터 저장소 CPU 또는 디스크"] -.->|"필요한 것만 로드"| S
```

```mermaid
sequenceDiagram
    participant C as 클라이언트
    participant V as vLLM
    C->>V: POST load_lora_adapter
    V-->>C: 로드 완료
    C->>V: completions, model=어댑터명
    V-->>C: 어댑터가 적용된 응답
```

## 예시
```
vllm serve meta-llama/Llama-3.2-3B-Instruct \
    --enable-lora \
    --lora-modules sql-lora=jeeejeee/llama32-3b-text2sql-spider
```
- 기업 교육 플랫폼: 고객사 30곳이 각자 말투 어댑터를 쓰되 GPU는 한 대.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| LoRA 교체 운영 | 한 기반 모델 + 여러 어댑터 서빙 |
| [LoRA](#lora) | 어댑터를 만드는 학습 기법 |
| 어댑터 병합 | 가중치에 합쳐 하나의 모델로 배포, 교체 불가 |
| [양자화](#quantization) | 가중치를 작게 저장, 어댑터 교체와는 별개 |

## 더 읽을거리
- [vLLM LoRA Adapters 문서](https://docs.vllm.ai/en/latest/features/lora.html) — 플래그와 동적 로딩.
- [S-LoRA (arXiv 2311.03285)](https://arxiv.org/abs/2311.03285) — 수천 어댑터 서빙 시스템.
