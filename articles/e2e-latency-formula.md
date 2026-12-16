# 종단 지연 계산

> 요청 하나가 **도착해서 마지막 토큰을 받을 때까지** 걸린 총 시간(E2E latency). 대략 **TTFT + (출력 토큰 수 − 1) × TPOT** 로 근사할 수 있다.

## 쉽게 말하면
택배 총 소요시간 = 접수·분류에 걸린 시간(TTFT) + 배달 구간 수 × 구간당 시간(토큰 수 × TPOT)이다. 짧은 답은 TTFT가, 긴 답은 TPOT가 총 시간을 좌우한다.

## 자세히
(vLLM Metrics 설계 문서, 2026-12-16 확인.)
- `vllm:e2e_request_latency_seconds`: 프런트엔드가 요청을 받은 시각(arrival_time)부터 마지막 토큰을 받을 때까지.
- `vllm:time_to_first_token_seconds`(TTFT): arrival_time부터 첫 토큰까지. 토큰화 등 입력 처리도 포함.
- `vllm:request_time_per_output_token_seconds`(TPOT) = (E2E − TTFT) / (출력 토큰 수 − 1). 출력이 0~1토큰이면 0으로 기록되어 벤치 도구 통계와 다를 수 있다.
- 위 식을 뒤집으면 **E2E = TTFT + (N − 1) × TPOT**. 예: TTFT 0.5초, TPOT 0.03초, 출력 201토큰 → 0.5 + 200×0.03 = 6.5초(직접 계산한 예).
- `vllm:inter_token_latency_seconds`(ITL)는 스트리밍 출력 이벤트 사이 간격으로, 한 이벤트에 토큰이 하나일 때만 TPOT와 비슷하다.
- 평균이 아닌 [p95·p99](#tail-latency-percentiles)로 SLO를 건다.

## 그림으로 보기
```mermaid
sequenceDiagram
  participant 클라이언트
  participant 서버
  클라이언트->>서버: 요청 (arrival)
  Note over 서버: 대기 + prefill = TTFT
  서버-->>클라이언트: 첫 토큰
  Note over 서버: 토큰마다 TPOT
  서버-->>클라이언트: 마지막 토큰 (E2E 끝)
```

## 예시
- 출력 길이를 두 배로 늘리면 E2E가 TPOT × 추가 토큰 수만큼 늘어난다. 요약 길이 제한이 지연 최적화의 가장 쉬운 방법인 이유다.

## 헷갈리는 것과 비교
| 지표 | 의미 |
|---|---|
| TTFT | 시작 속도 |
| TPOT/ITL | 흐르는 속도 |
| E2E | 전체 시간 |

## 더 읽을거리
- [vLLM Metrics 설계 문서](https://docs.vllm.ai/en/latest/design/metrics.html) — 지표 정의.
