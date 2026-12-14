# TTFT와 ITL 읽기

> **TTFT**(Time To First Token)는 요청을 보낸 뒤 **첫 토큰이 나오기까지**의 시간, **ITL**(Inter-Token Latency)은 그 뒤 **토큰과 토큰 사이** 간격이다. 앞은 "답이 시작되는 속도", 뒤는 "답이 흘러나오는 속도"를 본다.

## 쉽게 말하면
식당에서 주문 후 **첫 요리가 나오는 시간**(TTFT)과 이후 **요리가 이어서 나오는 간격**(ITL)이다. 첫 요리가 늦으면 답답하고, 중간에 자꾸 끊겨도 불편하다. 챗봇 사용자는 둘을 다르게 느끼므로 따로 잰다.

## 자세히
(vLLM 공식 문서 "Optimization and Tuning" v0.16.0을 2026-12-14에 읽었다. 정의는 업계 일반 용법이다.)
- **TTFT**: 대기열 시간 + 프롬프트 전체를 처리하는 **prefill** 시간이 대부분이다. 프롬프트가 길수록, 서버가 바쁠수록 커진다.
- **ITL**: 토큰 하나씩 만드는 **decode** 단계의 간격. 같은 지표를 TPOT(Time Per Output Token)로 부르기도 한다(도구마다 계산법이 조금 다를 수 있다).
- **vLLM의 조절 손잡이** `max_num_batched_tokens`: 문서는 작은 값(예: 2048)이 prefill이 decode를 덜 방해해 **ITL에 유리**하고, 큰 값이 한 배치에 prefill 토큰을 더 담아 **TTFT에 유리**하다고 설명한다. 처리량 목적이면 더 크게(문서 V1 지침은 특히 큰 GPU의 작은 모델에서 8192 초과) 잡으라고 한다. 버전에 따라 권고가 바뀌므로 쓰는 버전 문서를 확인한다.
- **chunked prefill**: V1에서는 기본으로 켜져 있다. decode 요청을 먼저 배치하고 남는 예산에 prefill을 채우며, 큰 prefill은 쪼갠다. 문서가 밝힌 이점은 더 나은 ITL과 GPU 활용이다.
- **읽는 법**: 평균보다 **백분위(p95, p99)**를 본다. 일부 사용자의 긴 대기가 평균에 묻힌다.

## 그림으로 보기
```mermaid
sequenceDiagram
  participant U as 사용자
  participant S as 서버
  U->>S: 요청 전송
  Note over S: 대기 + prefill
  S-->>U: 첫 토큰
  Note over U,S: TTFT = 요청부터 첫 토큰까지
  S-->>U: 다음 토큰
  Note over U,S: ITL = 토큰 사이 간격
  S-->>U: 다음 토큰
```
```mermaid
flowchart LR
  A["max_num_batched_tokens 작게"] --> B["ITL 유리"]
  C["max_num_batched_tokens 크게"] --> D["TTFT·처리량 유리"]
```

## 예시
- 사내 문서 요약 챗봇: 긴 문서를 넣으면 TTFT가 길어지므로 prefill 최적화(prefix 캐시)가 효과적.
- 음성 비서: ITL이 길면 말이 끊기므로 ITL 목표를 엄격히(예: p99 기준) 둔다.
- 교육 소재: 스트리밍 응답을 켠 챗봇과 끈 챗봇의 체감 차이 비교.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| TTFT | 첫 토큰까지. prefill·대기 중심 |
| ITL/TPOT | 토큰 사이. decode 중심 |
| E2E 지연 | TTFT + (출력 토큰 수 × ITL) |
| [처리량 대 지연](#throughput-vs-latency) | 시스템 전체 대 개별 요청의 균형 |

## 더 읽을거리
- [vLLM Optimization and Tuning (v0.16.0)](https://docs.vllm.ai/en/v0.16.0/configuration/optimization/) — TTFT·ITL 트레이드오프, chunked prefill(직접 읽음).
