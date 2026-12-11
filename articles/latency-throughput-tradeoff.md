# 지연-처리량 트레이드오프

> LLM 서빙에서 요청을 많이 묶어(배치) 처리하면 **전체 처리량은 오르지만 사용자 한 명이 느끼는 지연도 함께 오른다.** 둘 사이의 균형점을 고르는 일.

## 쉽게 말하면
엘리베이터에 한 명씩 태우면 그 사람은 빨리 가지만 시간당 수송 인원은 적다. 16명을 채워 가면 시간당 수송량은 크게 늘지만 먼저 탄 사람은 문이 닫힐 때까지 기다리고 층마다 선다. 어디까지 채울지가 서비스 설계다.

## 자세히
(Databricks "LLM Inference Performance Engineering: Best Practices" 기준 수치)
- **사용자별 지연** ≈ TTFT + TPOT × 출력 토큰 수. 출력이 길수록 TPOT가 지배한다([TTFT](#ttft-metric) 참고).
- **배치 효과(MPT-7B, A100 1장, 정적 배칭)**: 처리량이 배치 1의 약 0.9 req/s에서 배치 64의 약 12.5 req/s로 약 14배. 그때 지연은 약 4배가 됐다.
- **왜 처음엔 공짜 같은가**: 디코딩은 작은 배치에서 연산이 아니라 **GPU 메모리에서 가중치를 읽는 대역폭**이 병목이다. 가중치를 한 번 읽는 비용으로 여러 요청의 토큰을 함께 만들 수 있다. 배치가 커져 연산 한계(compute-bound)에 닿으면 배치를 두 배로 해도 처리량은 그대로고 지연만 늘어난다.
- **MBU(모델 대역폭 활용률)**: 7B fp16, TPOT 14ms이면 토큰당 약 14GB를 읽는 셈이라 약 1TB/s. 2TB/s GPU에서 MBU 50%. 배치가 커지면 MBU가 떨어진다.
- **GPU 늘리기의 한계**: Llama2-70B에서 GPU 4장→8장은 소배치 지연을 약 0.7배로만 줄였다(통신 오버헤드).
- **연속 배칭**: 정적/동적 배칭 대비 10~20배 처리량이 가능하다고 소개. 공유 온라인 서비스의 표준.
- **KV 캐시**: Llama2-70B, 배치 64, 1024토큰이면 fp16 약 20GiB(INT8 약 10GiB) — 배치를 키울 수 있는 한계가 메모리로 정해지기도 한다.

## 그림으로 보기
```mermaid
flowchart LR
    B1["배치 1<br/>지연 낮음·처리량 낮음"] --> B16["배치 16"] --> B64["배치 64<br/>처리량 약 14배·지연 약 4배"]
    B64 --> CB["더 키우면 연산 한계<br/>지연만 증가"]
```
```mermaid
quadrantChart
    title 서비스 유형별 목표
    x-axis 낮은 지연 --> 높은 지연
    y-axis 낮은 처리량 --> 높은 처리량
    "실시간 챗봇": [0.2, 0.35]
    "야간 대량 요약": [0.85, 0.9]
```

## 예시
- 챗봇: TTFT·ITL SLA를 지키는 선에서 배치를 제한. 
- 수만 건 문서를 밤새 분류: 지연은 상관없으니 배치를 크게 하고 GPU를 꽉 채운다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 지연(latency) | 한 요청이 기다리는 시간 |
| 처리량(throughput) | 단위 시간당 처리 요청·토큰 |
| [메모리 대역폭 병목](#memory-bandwidth-bound) | 소배치 디코딩이 느린 근본 이유 |
| [연속 배칭](#continuous-batching) | 요청이 끼어드는 방식으로 두 지표를 함께 개선 |

## 더 읽을거리
- [Databricks: LLM Inference Performance Engineering](https://www.databricks.com/blog/llm-inference-performance-engineering-best-practices) — 배치·MBU 수치(열어서 읽음)
- [NVIDIA NIM 벤치마킹 지표](https://docs.nvidia.com/nim/benchmarking/llm/latest/metrics.html) — TPS·RPS 정의
