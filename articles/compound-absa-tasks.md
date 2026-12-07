# 복합 ABSA 과제

> 측면 용어·범주·의견 용어·극성 네 요소 중 둘 이상을 한 번에 뽑는 ABSA 과제 묶음(AOPE, E2E-ABSA, ACSA, ASTE, TASD, ASQP 등).

## 쉽게 말하면
리뷰 분석을 "재료 찾기 → 맛 평가 → 이유 붙이기"로 따로따로 하면 앞 단계 실수가 뒤로 번진다. 복합 과제는 한 번에 "피자 – 맛있다 – 긍정"이라는 완성된 한 줄(튜플)을 만들어 내는 방식이다.

## 자세히
(Zhang 등 2022 서베이 기준. 예문: "The pizza is delicious, but the service is terrible")
- 요소 기호: a=측면 용어, c=[측면 범주](#aspect-category), o=의견 용어, p=극성.
- **AOPE**: {(a, o)} → (pizza, delicious), (service, terrible)
- **E2E-ABSA**: {(a, p)} → (pizza, POS), (service, NEG)
- **ACSA**: {(c, p)} → (food, POS), (service, NEG)
- **ASTE(삼중항)**: {(a, p, o)} → (pizza, POS, delicious)
- **TASD**: {(c, a, p)} → (food, pizza, POS)
- **ASQP(사중항)**: {(c, a, p, o)} → (food, pizza, POS, delicious)
- ASQP 논문(Zhang 등, EMNLP 2021)은 이를 "패러프레이즈 생성" 문제로 바꿔 요소를 자연어 문장으로 생성하게 하고, 파이프라인의 오류 누적을 피하면서 요소의 의미를 활용한다고 주장한다. 수치는 논문 본문에서 확인해야 한다.
- 접근법 흐름(서베이): 태깅·스팬 기반 → 질의응답(MRC) → 시퀀스 생성(GAS, Paraphrase 등) → 통합 생성(UIE). 최근은 생성 모델·LLM 중심(일반적 설명).
- 데이터: ASTE-Data-V2(영어, 노트북·식당), ACOS(영어, a·c·p·o 모두 주석).

## 그림으로 보기
```mermaid
flowchart LR
    A["단일 요소<br/>a / c / o / p"] --> B["쌍<br/>AOPE, E2E, ACSA"]
    B --> C["삼중항<br/>ASTE, TASD"]
    C --> D["사중항<br/>ASQP"]
```

```mermaid
flowchart TB
    S["리뷰 문장"] --> M["생성 모델"]
    M --> Q["food, pizza, POS, delicious"]
    M --> R["service, service, NEG, terrible"]
```

## 예시
- 고객센터 리뷰 1만 건에 ASQP를 적용하면 "배송-포장-부정-찌그러짐" 같은 튜플이 쌓이고, 범주·극성으로 집계해 개선 우선순위를 정한다([고객의 소리 분석](#voice-of-customer)).
- LLM에 "(범주, 측면, 극성, 의견) 목록을 JSON으로"라고 요청([LLM JSON 추출](#llm-json-extraction)).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| ASTE | 범주 없이 (측면, 극성, 의견) |
| TASD | 의견 용어 없이 (범주, 측면, 극성) |
| ASQP | 네 요소 모두 |
| [측면 기반 감성 분석](#aspect-based-sentiment) | 복합 과제는 그 하위 연구 흐름 |

## 더 읽을거리
- [ABSA 서베이 (Zhang 등, 2022)](https://arxiv.org/abs/2203.01054) — 과제 표(요소·출력 형식)의 출처
- [ASQP: Paraphrase Generation (EMNLP 2021)](https://arxiv.org/abs/2110.00796) — 사중항 예측 논문
