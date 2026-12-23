# RPP·QPP 지표

> LLM 재순위화기의 효율-효과 균형을 **하드웨어·런타임과 무관한 연산량(PetaFLOP)**으로 재는 두 지표. RPP = PetaFLOP당 순위 품질(예: nDCG), QPP = PetaFLOP당 처리 가능한 질의 수. Peng 외(EMNLP 2025 Industry).

## 쉽게 말하면
자동차 연비처럼 "기름 1리터(연산 1 PetaFLOP)로 얼마나 좋은 결과를 얻나(RPP)"와 "몇 대를 처리하나(QPP)"를 본다. 속도(시간)로 재면 기계마다 달라서 비교가 불공정하기 때문이다.

## 자세히
arXiv 2507.06223 HTML 본문과 검색 요약.
- **동기**: 지연 시간·순전파 횟수 같은 비용 대용 지표는 하드웨어·런타임에 크게 의존하고 호출당·토큰당 내부 연산 차이를 구분하지 못한다.
- **RPP**: 질의별 순위 지표 m(q)(nDCG·MRR·MAP)를 그 질의의 연산 비용(PetaFLOP)으로 나눈 값. 클수록 같은 연산 예산에서 좋은 품질.
- **QPP**: 질의당 평균 비용(PetaFLOP)의 역수. 1 PetaFLOP으로 처리 가능한 질의 수, 즉 처리량.
- **실험**: TREC-DL19·DL20, 주로 Flan-T5(Llama-3.1-8B-Instruct는 IRL·TourRank), BM25 상위 100개 재순위화. 추정기를 DeepSpeed·calflops 프로파일러와 비교해 일치한다고 보고.
- **핵심 결과(본문)**: **점별(pointwise)**이 RPP·QPP 최고(Flan-T5-large yes/no, DL19: RPP 72.67·QPP 111.1). 모델 규모를 키우면 효과 이득보다 효율 손실이 크다(Setwise.heapsort RPP 26.80→7.22→1.84, large→xl→xxl; QPP 40.0→10.42→2.61). Allpair 쌍별은 Flan-T5-xl에서 nDCG 0.713이지만 질의당 9,900호출로 RPP 약 0.10·QPP 약 0.146. TourRank(Llama-3.1-8B)는 nDCG 최고(DL19 0.757·DL20 0.777)이나 RPP 0.33·QPP 0.440. Setwise.heapsort는 효율을 유지하며 상위권 성능이라는 평가.
- **한계(논문)**: 구현 일관성 가정, 신구조에서 근사 오차 가능, 메모리 대역폭·에너지·부하 변동은 FLOPs에 안 잡힘.
- 이 논문은 모든 실험에서 상위 100개로 고정해 n을 바꾸지 않았다([후보 수의 한계 이득](#marginal-gain-top-n)은 별도 질문).

## 그림으로 보기
```mermaid
flowchart LR
    M["순위 지표 nDCG"] --> R["RPP = nDCG ÷ PetaFLOP"]
    C["질의당 PetaFLOP"] --> R
    C --> Q["QPP = 1 ÷ 질의당 PetaFLOP"]
```
```mermaid
flowchart TD
    P["점별: RPP·QPP 최고, 효과 보통"] --- A["쌍별 Allpair: 호출 9,900, 비효율"]
    A --- T["TourRank: nDCG 최고, 효율 낮음"]
```

## 예시
두 재순위화기가 nDCG는 비슷한데 A는 질의당 0.1 PetaFLOP, B는 1 PetaFLOP이면 A의 RPP·QPP가 10배다. 같은 서버 예산으로 A는 10배 많은 질의를 처리한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| RPP | 연산당 품질 |
| QPP | 연산당 처리량 |
| 지연 시간 | 하드웨어에 의존하는 시간 |
| [LLM 호출 수](#llm-call-count-cost) | FLOPs보다 거친 비용 대용 |

## 더 읽을거리
- [Efficiency-Effectiveness Reranking FLOPs for LLM-based Rerankers (arXiv 2507.06223)](https://arxiv.org/abs/2507.06223) — 지표·결과(HTML 확인).
