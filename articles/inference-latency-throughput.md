# 추론 지연과 처리량

> **지연(latency)은 요청 하나가 얼마나 빨리 답을 받느냐, 처리량(throughput)은 시스템이 단위 시간에 몇 건(몇 토큰)을 처리하느냐**다. 둘은 서로 당기는 관계라 서비스 목적에 따라 어디에 맞출지 정한다.

## 쉽게 말하면
식당에서 손님 한 명이 주문 후 음식을 받기까지의 시간이 지연이고, 한 시간에 내보내는 접시 수가 처리량이다. 주문을 모아서 한꺼번에 조리하면 접시 수(처리량)는 늘지만 첫 손님은 더 기다릴 수 있다.

## 자세히
(Anthropic "Reduce latency", Hugging Face LLM 최적화·연속 배칭 문서 직접 확인, 2026-12-10.)
- 지연은 모델 크기·프롬프트 복잡도·인프라에 좌우된다. Anthropic 문서는 **먼저 성능이 나오는 프롬프트를 만든 뒤** 지연을 줄이라고 권한다. 너무 일찍 줄이면 최고 성능을 못 본다.
- 측정 지표: **기준 지연**(프롬프트 처리+응답 생성 전체), **TTFT**(첫 토큰까지 걸린 시간 — 스트리밍에서 체감 속도를 좌우). 토큰당 속도(tokens/sec)도 본다.
- 지연을 줄이는 방법(Anthropic): ① 빠른 모델 선택(속도 우선이면 Claude Haiku 5.5, `effort: low`) ② 입력·출력 토큰 줄이기, `max_tokens` 한도, 단어 수보다 문장·문단 수로 길이 제한 ③ 스트리밍.
- 서빙 쪽 방법(HF): **투기적 디코딩**(작은 보조 모델이 후보 토큰을 내고 큰 모델이 한 번에 검증, 결과 정확도 동일), **정적 KV 캐시+`torch.compile`**(최대 약 4배 가속, 모델·하드웨어에 따라 다름), **연속 배칭**(끝난 요청 자리에 새 요청을 채워 처리량 유지).
- 트레이드오프: 배치를 키우면 처리량은 오르지만 개별 요청 대기가 늘 수 있다. 실시간 챗은 TTFT 위주, 야간 대량 처리는 처리량(비용) 위주로 설계한다.

## 그림으로 보기
```mermaid
sequenceDiagram
  participant U as 사용자
  participant M as 모델
  U->>M: 프롬프트 전송
  Note over U,M: TTFT 구간
  M-->>U: 첫 토큰
  M-->>U: 나머지 토큰 스트리밍
  Note over U,M: 전체 지연
```
```mermaid
flowchart LR
  A["배치 작게"] --> B["지연 낮음<br/>처리량 낮음"]
  C["배치 크게"] --> D["지연 높아질 수 있음<br/>처리량 높음"]
```

## 예시
- 고객 챗봇: 스트리밍+작은 모델로 TTFT 1초 안쪽을 목표로 한다.
- 매일 밤 10만 건 요약: 지연은 무관하니 배치 API·큰 배치로 처리량과 단가를 최적화한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 지연 | 요청 1건의 응답 시간 |
| TTFT | 첫 토큰까지의 시간, 체감 속도 |
| 처리량 | 단위 시간당 처리 건수·토큰 |
| [연속 배칭](#continuous-batching) | 처리량을 높이는 스케줄링 기법 |
| [배치 추론](#batch-inference) | 지연보다 처리량·비용을 택하는 사용 방식 |

## 더 읽을거리
- [Reduce latency (Anthropic)](https://docs.anthropic.com/en/docs/test-and-evaluate/strengthen-guardrails/reduce-latency) — 지표 정의와 지연 줄이는 법, 직접 읽음.
- [LLM inference optimization (Hugging Face)](https://huggingface.co/docs/transformers/main/en/llm_optims) — 투기적 디코딩·정적 KV 캐시, 직접 읽음.
- [Continuous batching (Hugging Face)](https://huggingface.co/docs/transformers/main/en/continuous_batching) — 처리량 유지 방식, 직접 읽음.
