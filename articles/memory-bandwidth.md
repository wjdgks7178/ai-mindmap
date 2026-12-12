# 메모리 대역폭

> 메모리 대역폭은 GPU가 **초당 메모리에서 읽고 쓸 수 있는 데이터량**(TB/s)이다. LLM이 토큰을 하나씩 생성하는 디코딩 단계는 대역폭에 묶여 있어, 같은 모델이라도 대역폭이 두 배인 GPU에서 거의 두 배 빠르다.

## 쉽게 말하면
도서관에서 책을 빌려 오는 **복도 폭**과 같다. 읽는 속도(연산)가 아무리 빨라도 복도가 좁으면 책이 늦게 도착한다. 디코딩은 책을 읽는 시간보다 가져오는 시간이 훨씬 긴 작업이다.

## 자세히
- **수치 예(kipply 글, A100 40GB)**: 연산 312 TFLOP/s, 대역폭 1.5 TB/s, GPU 간 통신 300 GB/s(방향당), 메모리 40GB. 연산÷대역폭 = 약 208 FLOP/바이트 — 이보다 연산 밀도가 낮은 작업은 대역폭 병목이다([연산 밀도](#arithmetic-intensity)).
- **왜 디코딩이 대역폭 병목인가**: 매 토큰마다 가중치 전체를 읽는데 파라미터당 연산이 약 2 FLOP뿐이다. 그래서 속도 상한은 가중치 크기 ÷ 대역폭([지연 어림](#latency-estimation)).
- **무엇이 대역폭을 소모하나**: ① 가중치 읽기 ② KV 캐시 읽기(길이에 비례해 커짐) ③ 활성값. Hugging Face 가이드는 MQA가 KV를 줄여 메모리 접근을 덜어 대역폭 병목을 완화한다고 설명한다.
- **FlashAttention의 아이디어**: 느린 GPU 메모리(HBM)와 빠른 온칩 SRAM 사이 접근을 줄여, 연산량이 더 많아도 더 빠르게 만든다(Hugging Face 가이드).
- **GPU 선택 기준(일반 지식)**: 추론 서버는 TFLOPS와 함께 **대역폭**과 **메모리 용량**(모델·KV 캐시가 들어가야 함)을 본다. 학습은 연산과 GPU 간 통신 비중이 더 크다. 사양은 제품·세대마다 다르므로 공식 사양표로 확인한다.

## 그림으로 보기
```mermaid
flowchart LR
  HBM[("GPU 메모리 HBM<br/>용량 크고 상대적으로 느림")] -- "대역폭 TB/s" --> C["연산 유닛"]
  SRAM[("온칩 SRAM<br/>작고 매우 빠름")] --- C
```
```mermaid
flowchart TD
  B["대역폭 병목"] --> S1["모델을 작게·양자화"]
  B --> S2["KV 캐시 축소: MQA·GQA"]
  B --> S3["HBM 접근 줄이기: FlashAttention"]
  B --> S4["대역폭 높은 GPU"]
```

## 예시
- 같은 모델을 대역폭 1TB/s 대 2TB/s GPU에서 돌리면 디코딩 속도 상한이 약 2배 차이난다.
- 로컬 PC에서 큰 모델이 느린 이유: GPU 대신 일반 메모리(대역폭이 훨씬 낮음)에서 읽기 때문(일반 지식).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 메모리 대역폭 | 초당 옮길 수 있는 데이터량 |
| 메모리 용량 | 올릴 수 있는 모델·캐시 크기(GB) |
| [연산 능력](#arithmetic-intensity) | 초당 계산량(TFLOPS) |
| [KV 캐시](#kv-cache) | 대역폭을 소모하는 주요 데이터 |

## 더 읽을거리
- [Transformer Inference Arithmetic — kipply](https://kipp.ly/transformer-inference-arithmetic/) — A100 사양과 병목(열어 확인)
- [Optimizing LLMs for Speed and Memory — Hugging Face](https://huggingface.co/docs/transformers/main/en/llm_tutorial_optimization) — MQA·FlashAttention(열어 확인)
