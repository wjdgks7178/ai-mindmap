# TPOT 읽기

> **TPOT**(Time Per Output Token)는 한 요청에서 **첫 토큰 이후 토큰 하나를 만드는 데 걸리는 평균 시간**이다. 계산식은 `(전체 지연 − TTFT) ÷ (출력 토큰 수 − 1)`이고, ITL과 거의 같은 뜻으로 쓰인다.

## 쉽게 말하면
책을 소리 내어 읽는 속도를 잰다고 하자. 책을 펴고 첫 글자를 읽기까지 걸린 시간은 따로 빼고, 그 뒤 **한 글자당 평균 시간**만 계산하는 것이 TPOT다. 빠른 낭독자는 TPOT가 작다.

## 자세히
(NVIDIA 블로그 "LLM Inference Benchmarking: Fundamental Concepts"를 2026-12-14에 읽었다.)
- **정의와 식**: NVIDIA 글은 ITL을 TPOT라고도 부르며 GenAI-Perf 기준 `ITL = (e2e_latency − TTFT) / (총 출력 토큰 − 1)`로 계산한다. 분모에서 1을 빼므로 첫 토큰이 제외되어 **디코딩 단계만** 반영한다. `e2e_latency = TTFT + generation_time`.
- **도구마다 다르다**: 글에 따르면 GenAI-Perf는 첫 토큰을 평균에서 빼지만, LLMPerf는 ITL 평균에 TTFT를 포함한다. 같은 이름의 지표도 도구에 따라 값이 달라질 수 있으니 비교 전에 정의를 확인한다.
- **계산 예(글의 가상 숫자)**: TTFT 0.5초, 전체 2.5초, 출력 101토큰이면 TPOT = (2.5−0.5)/(101−1) = 0.02초(20ms). 사용자별 TPS는 101/2.5 ≈ 40.4 토큰/초이고, 1/TPOT = 50 토큰/초에 출력이 길수록 가까워진다.
- **사람의 체감**: TPOT 20ms는 초당 약 50토큰이다. 한국어 글은 토큰이 더 쪼개질 수 있어 같은 TPOT라도 글자 속도가 다를 수 있다(일반 해석).
- **함께 볼 지표**: TTFT, 시스템 TPS(전체 처리량), 동시 요청 수. 평균만 보지 말고 p95·p99를 같이 본다([TTFT와 ITL](#ttft-itl-metrics)).

## 그림으로 보기
```mermaid
flowchart LR
  A["요청 전송"] --> B["TTFT<br/>첫 토큰"] --> C["생성 구간<br/>generation_time"] --> D["마지막 토큰"]
  C --> E["TPOT = 생성 구간 ÷ (토큰 수 − 1)"]
```
```mermaid
flowchart TD
  E2E["e2e 지연"] --> T["TTFT"]
  E2E --> G["생성 시간 = TPOT × (N−1)"]
```

## 예시
```python
def tpot(e2e, ttft, n_tokens):
    return (e2e - ttft) / (n_tokens - 1)

print(tpot(2.5, 0.5, 101))   # 0.02초
```
- 챗봇 SLO 예: p95 TTFT 1초 이하, p95 TPOT 50ms 이하(숫자는 예시).
- 교육 소재: 같은 질문을 두 모델에 보내 TTFT·TPOT를 직접 재 보고 체감 차이를 설명.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| TTFT | 첫 토큰까지의 시간 |
| TPOT/ITL | 첫 토큰 이후 평균 간격 |
| TPS(사용자별) | 출력 토큰 ÷ 전체 지연. TTFT가 섞여 TPOT 역수보다 작음 |
| [처리량 대 지연](#throughput-vs-latency) | 시스템 전체 TPS와 개별 지연 사이의 균형 |

## 더 읽을거리
- [LLM Inference Benchmarking: Fundamental Concepts (NVIDIA)](https://developer.nvidia.com/blog/llm-benchmarking-fundamental-concepts/) — TTFT·ITL·TPS 정의와 도구별 차이(직접 읽음).
