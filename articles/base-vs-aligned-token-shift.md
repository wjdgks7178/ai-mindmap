# 기반 모델과 정렬 모델의 토큰 분포 차이

> 같은 계열의 **기반(base) 모델**과 **정렬(aligned) 모델**(SFT·RLHF를 거친 채팅·지시 모델)이 같은 글을 쓸 때, 다음 토큰을 고르는 확률 분포를 비교해 보면 **대부분의 위치에서 거의 같고, 다른 곳은 주로 말투·형식 토큰**이다. URIAL 논문(2023)의 분석이다.

## 쉽게 말하면
같은 지식을 가진 두 사람이 있는데, 한 사람은 사회생활 교육을 받았다. 같은 질문에 답하면 핵심 내용(고유명사·숫자)은 거의 같고, 차이는 "안녕하세요, 좋은 질문이에요!"로 시작하고 "요약하면…"으로 끝내는 말투에서 난다. 모델의 지식은 사전학습에서 오고, 정렬 훈련은 말투 습관을 얹었다는 증거 중 하나다.

## 자세히
(확인: Lin 외, "The Unlocking Spell on Base LLMs: Rethinking Alignment via In-Context Learning"(arXiv 2312.01552, 2023.12) 2~3절 직접 읽음. 7B급 모델 쌍 3개와 1,000개 예시에서의 결과이며 다른 크기·모델로의 일반화는 논문의 주장이다. 2026-12-29.)
- **측정 방법**: 정렬 모델이 생성한 답의 각 토큰 위치에서, 같은 앞부분을 받은 기반 모델이 그 토큰에 부여한 **순위(base rank η)**를 센다. η=1이면 기반 모델도 1순위로 고른 **unshifted**, 2~3이면 **marginal**, 3 초과면 **shifted**다.
- **결과(7B 쌍 3개)**: Llama-2(base)→Llama-2-chat(RLHF) **unshifted 77.7% / marginal 14.5% / shifted 7.8%**, Llama-2→Vicuna-7b-v1.5(SFT) 82.4% / 12.8% / 4.8%, Mistral→Mistral-Instruct(SFT) 82.2% / 12.5% / 5.2%. 즉 정렬 모델의 토큰 중 평균 **92.2%(Llama-2 쌍)가 기반 모델의 상위 3순위 안**에 있다. shifted 비율은 5~7%대다.
- **어디가 달라지나**: shifted 위치의 대표 토큰은 문체·담화 표지(`Thank`, `Hello`, `Here`, `However`, `To`)와 **안전·거절 관련 토큰**(`cannot`, `sorry`, `apolog`, `must point (out)`)이다. 목록을 만드는 `1 (.)`, 요약을 시작하는 `Rem(ember)`도 있다. 반면 지식을 담은 단어(예: 질문의 답 "Chihuahua"와 그 몸무게·길이)는 대부분 unshifted 위치에 있었다.
- **시간에 따른 변화**: 분포 차이는 **답의 앞부분(초기 토큰)에서 크고 뒤로 갈수록 줄어든다**(KL 발산·기반 순위 지표로 확인). 기반 모델에 "Thank you for asking! The" 같은 접두를 주면 튜닝 없이도 유창한 답이 나온다는 관찰이 나온다.
- **이 관찰의 활용**: 논문은 이를 근거로 가중치 튜닝 없이 시스템 프롬프트와 문체 예시 3개로 정렬하는 URIAL을 제안했다([표면적 정렬 가설](#superficial-alignment-hypothesis)).
- **한계**: 이 분석은 **토큰 순위**를 보는 것이라서 정렬이 만드는 안전성의 신뢰성·복잡한 추론 능력까지 설명하지는 않는다. 후속 연구는 후처리 데이터가 늘수록 추론 성능이 계속 오른다며 가설이 단순화라고 비판한다([문체를 넘어선 정렬](#alignment-beyond-style)).

## 그림으로 보기
```mermaid
flowchart LR
  P["같은 앞부분"] --> B["기반 모델: 토큰 확률"]
  P --> A["정렬 모델: 토큰 확률"]
  A --> T["정렬 모델이 고른 토큰 o_t"]
  B --> R["기반 모델에서 o_t의 순위"]
  R --> C{"순위"}
  C -->|"1"| U["unshifted 77.7%"]
  C -->|"2~3"| M["marginal 14.5%"]
  C -->|"4 이상"| S["shifted 7.8%"]
```
```mermaid
flowchart TD
  K["지식 단어: 답, 수치"] --> U2["대부분 unshifted"]
  ST["문체·안전 토큰: Thank, Here, However, sorry"] --> S2["shifted에 집중"]
```

## 예시
"치와와는 어떤 개야?"라는 질문에서 정렬 모델은 "Thank you for asking! The Chihuahua is ..."로 시작한다. `Thank`는 기반 모델이 낮게 평가한 shifted 토큰이지만, 이후 "Chihuahua"와 크기·무게 정보는 기반 모델도 상위로 고른 unshifted 토큰이었다(논문 그림 2의 예).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| unshifted | 기반·정렬 모델이 같은 1순위 토큰 |
| shifted | 기반 모델에서는 낮은 순위(η>3)인 토큰 |
| 기반 모델 | 사전학습만 한 모델 |
| 정렬 모델 | SFT·RLHF 등으로 지시를 따르도록 튜닝 |
| [표면적 정렬 가설](#superficial-alignment-hypothesis) | 이 관찰이 지지하는 가설 |

## 더 읽을거리
- [The Unlocking Spell on Base LLMs (URIAL)](https://arxiv.org/pdf/2312.01552) — 토큰 분포 차이 분석과 URIAL(직접 읽음).
- [Revisiting the Superficial Alignment Hypothesis](https://arxiv.org/abs/2410.03717) — 후속 반론(초록 직접 읽음).
