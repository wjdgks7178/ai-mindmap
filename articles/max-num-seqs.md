# max_num_seqs

> vLLM이 **한 스텝에서 동시에 다루는 요청(시퀀스) 수의 상한**. 크면 처리량이 늘 수 있지만 KV 캐시를 더 많이 먹어 선점·지연이 생길 수 있다.

## 쉽게 말하면
식당 한 주방이 동시에 조리하는 주문 수다. 너무 많이 받으면 재료 공간(KV 캐시)이 모자라 일부 주문을 접어 두고(선점) 나중에 다시 시작해야 한다.

## 자세히
(vLLM 최적화 문서, 2026-12-16 확인. 문서는 기본값 숫자를 제시하지 않는다.)
- 메모리 압박 시 `max_num_seqs` 또는 `max_num_batched_tokens`를 **줄이면** 배치당 동시 요청이 줄어 KV 캐시 수요가 낮아진다.
- 선점이 잦다면 다른 수단과 함께 쓴다: `gpu_memory_utilization` 올리기, 텐서 병렬(예: 70B에 `tensor_parallel_size=4`) 등.
- 너무 낮추면 GPU가 놀아 처리량이 떨어진다. 선점 지표(경고 로그, Prometheus, `disable_log_stats=False`)를 보면서 조금씩 조정한다.

## 그림으로 보기
```mermaid
flowchart TD
  A["max_num_seqs 높음"] --> B["동시 요청 많음"]
  B --> C["KV 캐시 사용 증가"]
  C --> D{"공간 부족?"}
  D -->|"예"| E["선점·재계산<br/>꼬리 지연 증가"]
  D -->|"아니오"| F["처리량 증가"]
```

## 예시
- 선점 경고가 반복되면 `--max-num-seqs`를 절반으로 줄여 보고 p99 지연이 개선되는지 비교한다.

## 헷갈리는 것과 비교
| 설정 | 단위 |
|---|---|
| max_num_seqs | 요청 수 |
| [max_num_batched_tokens](#max-num-batched-tokens) | 토큰 수 |

## 더 읽을거리
- [vLLM Optimization and Tuning](https://docs.vllm.ai/en/latest/configuration/optimization.html) — 선점 완화 방법.
