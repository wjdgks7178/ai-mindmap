# SWAP과 RECOMPUTE

> KV 캐시 공간이 모자라 요청을 **선점(preemption)** 할 때, 그 요청의 상태를 **CPU 메모리로 옮겨 두었다 되돌리는 방식(SWAP)** 과 **버렸다가 나중에 다시 계산하는 방식(RECOMPUTE)** 두 가지가 있다.

## 쉽게 말하면
책상이 꽉 찼을 때 읽던 책을 **서랍에 넣어 뒀다 꺼내는 것**(SWAP)과 **책을 치우고 나중에 처음부터 다시 읽는 것**(RECOMPUTE)의 차이다. 서랍이 멀면(CPU↔GPU 전송이 느리면) 다시 읽는 편이 낫기도 하다.

## 자세히
(vLLM 최적화 문서를 2026-12-16에 읽었다.)
- 선점은 배치된 요청의 KV 캐시가 GPU에 다 안 들어갈 때 일어난다. 문서: 선점된 요청은 KV 공간이 다시 생기면 **재계산**된다. 견고성은 지키지만 E2E 지연이 늘 수 있다.
- **V1의 기본은 RECOMPUTE**이다. 문서는 V1 구조에서 재계산 오버헤드가 더 낮기 때문이라고 설명한다. SWAP의 동작 자체는 해당 문서가 설명하지 않는다(일반적으로 KV 블록을 CPU로 복사하는 방식으로 알려져 있다).
- 선점 감지: 경고 로그(`PreemptionMode.RECOMPUTE ... total_cumulative_preemption_cnt`), Prometheus 지표, `disable_log_stats=False`.
- 완화책: `gpu_memory_utilization` 올리기(CUDA/ROCm 기본 1.0), `max_num_seqs`·`max_num_batched_tokens` 줄이기, `tensor_parallel_size` 늘려 가중치 메모리 아끼기(예: 70B에 4), `pipeline_parallel_size`(지연 불이익 주의).
- 선점이 잦으면 재계산 때문에 [꼬리 지연](#tail-latency-percentiles)이 커진다.

## 그림으로 보기
```mermaid
flowchart TD
  A["KV 캐시 부족"] --> B["요청 선점"]
  B --> C{"방식"}
  C -->|"SWAP"| D["KV를 CPU로 복사"]
  C -->|"RECOMPUTE"| E["KV 버림"]
  D --> F["공간 생기면 복사해 복귀"]
  E --> G["공간 생기면 prefill 재실행"]
```

## 예시
- 로그에 선점 경고가 계속 보이면: 동시 요청을 `max_num_seqs`로 줄이거나 GPU를 늘려 TP를 키운다.
- 지표로 선점 횟수가 p99 지연 상승과 같이 움직이는지 대시보드에서 본다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| SWAP | 상태를 보존, 전송 비용 |
| RECOMPUTE | 상태 폐기, 계산 비용(V1 기본) |
| 요청 거절/대기 | 처음부터 안 받는 것; 선점은 이미 실행 중인 것을 멈춤 |

## 더 읽을거리
- [vLLM Optimization and Tuning](https://docs.vllm.ai/en/latest/configuration/optimization.html) — 선점 감지·완화.
