# max_num_batched_tokens

> vLLM이 **한 번의 스케줄링 스텝(배치)에서 처리하는 토큰 수의 상한**. 작게 잡으면 토큰 간 지연(ITL)에, 크게 잡으면 첫 토큰 시간(TTFT)과 처리량에 유리하다.

## 쉽게 말하면
엘리베이터 한 번에 태울 수 있는 총 인원이다. 정원이 작으면 한 번 이동이 빨라 기다리는 사람의 불편이 줄지만 오가는 횟수가 늘고, 정원이 크면 한꺼번에 많이 나르지만 한 번이 오래 걸린다.

## 자세히
(vLLM Optimization and Tuning, 2026-12-16 확인.)
- 문서 기준: **2048 부근**은 ITL에 유리(prefill이 decode를 덜 방해), **8192 초과**는 처리량에 유리하며 특히 큰 GPU의 작은 모델에서 그렇다. 예제 코드는 16384를 쓴다. 버전별 권고가 바뀌므로 쓰는 버전 문서를 본다.
- chunked prefill이 꺼져 있으면 `max_num_batched_tokens`를 `max_model_len` 이상으로 맞춰야 한다(문서).
- 메모리가 부족해 [선점](#swap-vs-recompute)이 잦을 때는 이 값이나 `max_num_seqs`를 **줄여** 동시 처리량을 낮춘다(KV 캐시 수요 감소).
- 관련 지표: [TTFT·ITL](#ttft-itl-metrics), [꼬리 지연](#tail-latency-percentiles).

## 그림으로 보기
```mermaid
flowchart LR
  A["작은 값 예 2048"] --> B["ITL 유리<br/>TTFT·처리량 불리"]
  C["큰 값 예 8192 이상"] --> D["처리량·TTFT 유리<br/>ITL 흔들림"]
```

## 예시
```bash
vllm serve <model> --max-num-batched-tokens 2048   # 챗봇: 부드러운 스트리밍
vllm serve <model> --max-num-batched-tokens 16384  # 배치 요약: 처리량
```

## 헷갈리는 것과 비교
| 설정 | 의미 |
|---|---|
| max_num_batched_tokens | 스텝당 총 토큰 수 |
| [max_num_seqs](#max-num-seqs) | 스텝당 동시 요청 수 |
| max_model_len | 요청 하나의 최대 길이 |

## 더 읽을거리
- [vLLM Optimization and Tuning](https://docs.vllm.ai/en/latest/configuration/optimization.html) — 값별 트레이드오프와 선점 완화.
