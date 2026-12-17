# LLM 서빙 모니터링

> 직접 모델을 서빙할 때 **지연, 처리량(토큰/초), 대기열, KV 캐시·GPU 메모리** 같은 지표를 계속 관찰해 병목과 장애를 잡는 일.

## 쉽게 말하면
식당 주방의 대기 주문 수, 조리 시간, 냉장고 공간을 계기판으로 보는 것과 같다. 계기판이 없으면 손님이 불평하기 전까지 병목을 모른다.

## 자세히
(vLLM 공식 문서 *Metrics*, V1 엔진의 Prometheus `/metrics` 엔드포인트 — 직접 읽음)
| 지표 | 의미 |
|---|---|
| `vllm:num_requests_running` | 현재 실행 중인 요청 수 |
| `vllm:num_requests_waiting` | 대기 중인 요청 수 — 늘어나면 용량 부족 신호 |
| `vllm:kv_cache_usage_perc` | KV 캐시 블록 사용 비율(0~1) — 1에 가까우면 새 요청이 막히거나 밀림 |
| `vllm:time_to_first_token_seconds` | 첫 토큰까지의 시간(TTFT, 히스토그램) |
| `vllm:request_time_per_output_token_seconds` | 요청의 출력 토큰당 시간(TPOT) = (전체 지연 − TTFT) ÷ (출력 토큰 수 − 1) |
| `vllm:inter_token_latency_seconds` | 스트리밍 출력 사이 간격(한 번에 여러 토큰이 나오면 TPOT과 다름) |
| `vllm:e2e_request_latency_seconds` | 요청 전체 지연 |
| `vllm:prompt_tokens_total` / `vllm:generation_tokens_total` | 처리한 입력/생성 토큰 누계 → 초당 변화율이 처리량 |
| `vllm:request_success_total` | 종료 사유별(stop·length·abort) 완료 수 |
- **봐야 할 신호(해석)**: 대기 요청이 계속 늘고 KV 캐시 사용률이 높으면 GPU·메모리 증설이나 동시성 제한이 필요. `length`로 끝나는 요청이 많으면 최대 출력 한도에 자주 걸림 → [잘린 출력 처리](#truncated-output-handling). `abort`가 많으면 클라이언트 타임아웃.
- **경보 예**: TTFT p95가 목표(예: 2초)를 넘음, 대기열 길이가 N 초과, KV 캐시 90% 이상 지속, 오류율 상승.
- **표현 주의**: 지표 이름은 버전마다 바뀐다. 위는 이 문서가 나열한 V1 엔진 기준이며 `gpu_cache_usage_perc` 같은 옛 이름은 이 페이지에 없었다.
- **GPU 자체 지표**: 메모리·사용률·온도는 별도(예: NVIDIA DCGM)로 수집한다(일반 관행, 이 글에서 직접 확인하지 않음).
- **비용 연결**: 처리량·가동률을 알아야 [손익분기 가동률](#break-even-utilization)을 현실 값으로 계산한다.

## 그림으로 보기
```mermaid
flowchart LR
    S["vLLM 서버 /metrics"] --> P["Prometheus 수집"]
    P --> G["대시보드·경보"]
    G --> A["증설·동시성 조정·모델 변경"]
```
```mermaid
flowchart TD
    W["대기 요청 증가"] --> K{"KV 캐시 사용률 높음?"}
    K -->|"예"| M["메모리 부족: 증설·동시성 제한"]
    K -->|"아니오"| C["계산 병목: 배칭·GPU 추가"]
```

## 예시
- 대시보드 패널: TTFT p50/p95, `num_requests_waiting`, `kv_cache_usage_perc`, 초당 생성 토큰(`rate(vllm:generation_tokens_total[1m])`).
- 교육 포인트: "AI 서비스가 느려요"의 원인을 지표로 좁히는 실습.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| TTFT | 첫 토큰까지의 시간 |
| TPOT·토큰 간 지연 | 이후 토큰 속도 |
| [KV 캐시](#kv-cache) | 메모리 지표의 대상 |
| [vLLM](#vllm) | 이 지표를 내는 서빙 엔진 |

## 더 읽을거리
- [vLLM Metrics](https://docs.vllm.ai/en/latest/design/metrics.html) — 지표 이름과 의미(직접 읽음).
