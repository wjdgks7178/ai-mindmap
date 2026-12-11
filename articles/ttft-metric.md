# TTFT 첫 토큰 시간

> Time To First Token. 요청을 보낸 뒤 **첫 토큰이 도착할 때까지** 걸리는 시간. 스트리밍 응답에서 사용자가 "반응이 시작됐다"고 느끼는 체감 속도를 정한다.

## 쉽게 말하면
식당에서 주문 후 첫 접시가 나오기까지의 시간이다. 코스 전체가 끝나는 시간(전체 지연)이 같아도, 첫 요리가 3초 만에 나오면 덜 지루하고 30초 뒤에 나오면 답답하다. 그동안 주방은 주문을 대기열에서 기다리고, 재료를 손질(프리필)한다.

## 자세히
(NVIDIA NIM/AIPerf 벤치마킹 문서의 정의 기준)
- **TTFT** = 대기열 시간 + 프리필(입력 프롬프트 처리, KV 캐시 구성) + 네트워크 지연. 프롬프트가 길수록 늘어난다.
- **E2E 지연** = TTFT + 생성 시간.
- **ITL(토큰 간 지연, 또는 TPOT)** = (E2E − TTFT) / (출력 토큰 수 − 1). 디코딩 단계 속도만 반영.
- **사용자별 TPS** ≈ 1/ITL (출력이 길수록). **시스템 TPS** = 총 출력 토큰 / (마지막 응답 − 첫 요청 시각), **RPS** = 완료 요청 수 / 시간.
- 계산 예(문서 예시 아닌 가상 값): TTFT 200ms, E2E 2,000ms, 출력 101토큰이면 ITL = 1,800/100 = 18ms, 사용자별 약 50.5 tokens/s.
- **스트리밍**(Hugging Face TGI 문서): 토큰을 생성되는 대로 SSE(Server-Sent Events)로 흘려 보내 체감 지연을 줄인다. 초당 100토큰 서버가 1,000토큰을 만들면 전체 10초는 같지만 사용자는 즉시 첫 글자를 보고 5초에 절반을 읽는다.
- **줄이는 방법**: 프롬프트 줄이기·프롬프트 캐싱, 대기열을 줄이는 오토스케일링, 프리필·디코딩 분리 배치, 투기적 디코딩은 주로 ITL에 효과(TTFT보다). 

## 그림으로 보기
```mermaid
sequenceDiagram
    participant U as 사용자
    participant S as 서버
    U->>S: 요청 전송
    Note over S: 대기열 → 프리필
    S-->>U: 첫 토큰
    Note over U,S: ← TTFT →
    S-->>U: 토큰 2, 3, 4 … (간격 = ITL)
    S-->>U: 마지막 토큰
    Note over U,S: ← E2E 지연 →
```

## 예시
챗봇 SLA를 "TTFT p95 < 1초, ITL < 50ms(초당 20토큰 이상)"처럼 둘로 건다. 긴 문서를 통째로 넣는 요약 기능은 TTFT가 수 초가 될 수 있어, 로딩 표시를 따로 둔다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| TTFT | 첫 토큰까지. 프리필·대기열 영향 |
| ITL/TPOT | 토큰 사이 간격. 디코딩 속도 |
| E2E 지연 | 전체 완료까지 |
| [지연-처리량 트레이드오프](#latency-throughput-tradeoff) | 배치를 키우면 처리량은 오르고 지연도 오름 |

## 더 읽을거리
- [NVIDIA NIM LLM 벤치마킹 지표](https://docs.nvidia.com/nim/benchmarking/llm/latest/metrics.html) — TTFT·ITL·TPS 정의와 공식(열어서 읽음)
- [TGI: Streaming](https://huggingface.co/docs/text-generation-inference/conceptual/streaming) — 스트리밍과 SSE 설명
