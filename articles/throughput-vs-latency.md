# 처리량 대 지연

> LLM 서빙에서 **한 번에 더 많은 요청을 묶어 처리하면 전체 처리량은 늘지만 개별 요청의 지연은 늘 수 있다.** 어느 쪽을 우선할지는 서비스 성격(실시간 대화 vs 대량 배치)이 정한다.

## 쉽게 말하면
버스를 가득 채워 출발하면 한 번에 많은 사람을 옮길 수 있다(처리량). 하지만 먼저 탄 사람은 출발을 기다려야 한다(지연). 택시는 바로 가지만 같은 시간에 옮기는 사람 수가 적다.

## 자세히
(vLLM 논문 초록(arXiv 2309.06180, SOSP 2023)과 vLLM 공식 문서의 최적화·튜닝 페이지를 2026-12-13에 읽었다. 문서는 버전에 따라 바뀐다.)
- **지표**
  - **처리량(throughput)**: 단위 시간에 처리하는 토큰·요청 수.
  - **TTFT**(time to first token): 요청 후 첫 토큰이 나올 때까지의 시간.
  - **ITL**(inter-token latency): 토큰과 토큰 사이 간격.
- **vLLM 논문의 주장**: PagedAttention으로 KV 캐시 낭비(단편화·중복)를 "거의 0"으로 줄이고, 같은 지연 수준에서 FasterTransformer·Orca 같은 시스템보다 처리량을 **2~4배** 높인다고 한다. 이득은 긴 시퀀스, 큰 모델, 복잡한 디코딩에서 더 크다고 한다(저자 주장). KV 캐시 메모리를 아끼면 더 많은 요청을 한 배치에 넣을 수 있다는 논리다.
- **vLLM 문서의 핵심 다이얼 `max_num_batched_tokens`(한 스텝에 처리할 토큰 상한)**
  - **작게(예: 2048)**: ITL이 좋아진다(디코딩을 늦추는 prefill이 줄어서).
  - **크게**: TTFT가 좋아진다(한 배치에 prefill 토큰을 더 많이 처리). 처리량 최적화에는 특히 큰 GPU의 작은 모델에서 **8192 초과**를 권한다.
- **청크 prefill(문서)**: V1에서 가능하면 기본 활성. 스케줄러가 대기 중인 디코딩 요청을 먼저 처리하고 남은 예산으로 prefill을 하며, 안 들어가는 prefill은 나눈다. 계산 중심인 prefill과 메모리 중심인 디코드를 섞어 ITL을 개선하고 GPU를 더 바쁘게 한다.
- **선점(preemption)의 위험(문서)**: KV 캐시가 부족하면 요청을 선점해 다시 계산하며, "선점과 재계산이 종단 간 지연에 나쁜 영향을 줄 수 있다"고 경고한다. 완화: `gpu_memory_utilization` 올리기·미설정, `max_num_seqs`/`max_num_batched_tokens` 낮추기, `tensor_parallel_size`·`pipeline_parallel_size` 조정(동기화 오버헤드·지연 대가가 있음). 선점 횟수는 Prometheus 지표로 모니터링.
- **선택 기준(해석)**: 챗봇은 TTFT·ITL(체감 속도)을, 야간 대량 요약 같은 오프라인 작업은 처리량·비용을 우선한다. 같은 서버를 두 용도로 쓰면 SLA를 나눠 설정한다.

## 그림으로 보기
```mermaid
flowchart LR
  B["배치 크기·토큰 예산 증가"] --> T["처리량 증가"]
  B --> L["개별 지연 증가 가능"]
```
```mermaid
flowchart TD
  K["max_num_batched_tokens"] --> S["작게: ITL 좋음"]
  K --> M["크게: TTFT·처리량 좋음"]
  M --> P["KV 캐시 부족 시 선점<br/>지연 악화"]
```

## 예시
- 사내 챗봇: `max_num_batched_tokens`를 작게 두고 ITL을 지켜 스트리밍이 매끄럽게 한다.
- 야간 문서 대량 처리: 값을 크게 두어 GPU를 꽉 채워 총 처리 시간과 비용을 줄인다.
- 교육 소재: 같은 부하 시험을 설정 두 가지로 돌려 TTFT·ITL·처리량을 표로 비교.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [연속 배칭](#continuous-batching) | 요청을 스텝 단위로 들이고 빼며 GPU를 놀리지 않는 기법. 이 글은 그 결과의 트레이드오프 |
| [KV 캐시](#kv-cache) | 이전 토큰의 계산 결과를 저장. 부족하면 선점·지연 |
| [PagedAttention](#paged-attention) | KV 캐시 낭비를 줄이는 메모리 관리 방식 |
| [vLLM](#vllm) | 이를 구현한 서빙 엔진 |

## 더 읽을거리
- [Efficient Memory Management for LLM Serving with PagedAttention (arXiv 2309.06180)](https://arxiv.org/abs/2309.06180) — 처리량 2~4배 주장(초록 직접 읽음).
- [vLLM 최적화 문서](https://docs.vllm.ai/en/latest/configuration/optimization/) — max_num_batched_tokens, 청크 prefill, 선점(직접 읽음).
