# 측면 범주

> 리뷰 속 구체적 표현("배터리가 빨리 닳아요")을 미리 정한 상위 분류표(예: BATTERY#OPERATION_PERFORMANCE)의 칸에 넣는 것. 표현이 문장에 없어도 칸은 정할 수 있다.

## 쉽게 말하면
식당 후기 수백 건을 읽고 "음식, 서비스, 가격, 분위기"라는 네 서랍에 의견을 나눠 담는다고 생각하자. "국수가 불었어요"와 "파스타가 퍽퍽해요"는 단어가 달라도 같은 서랍(음식 품질)에 들어간다. 이 서랍이 측면 범주다. 서랍 이름표는 사람이 미리 정해 둔다.

## 자세히
- **측면 용어와의 차이**: [측면 용어](#aspect-term-extraction)는 문장에 실제로 나온 낱말("sake list")이고, 측면 범주는 사전에 정한 목록에서 고르는 라벨이다. 용어가 없는 문장("재방문 의사 있음")도 범주(예: 전반 만족)는 붙일 수 있다.
- **SemEval-2016 Task 5 (Pontiki 등, 2016)** 정의: 범주는 **개체(E)#속성(A)** 쌍이다. E와 A는 미리 정한 목록에서 고른다(예: 개체 food·service, 속성 price·quality). 이 과제의 Slot1이 범주 식별이고 Slot2가 의견 대상 표현(OTE), Slot3이 극성이다.
- **규모**: 같은 논문 기준 7개 도메인·8개 언어, 문장 수준 주석 47,654건(SB1).
- **예**: "Their sake list was extensive…" → `drinks#style_options`(대상 "sake list", 긍정), 같은 문장의 다른 의견 → `service#general`(대상 null, 긍정). 한 문장에 범주가 여러 개일 수 있고, 대상이 없으면 null.
- **기준선(baseline)**: 대회 주최 측은 문장마다 단어 빈도 특징으로 범주별 SVM을 학습해 확률이 임계값을 넘는 범주를 모두 붙이는 다중 라벨 분류를 썼다. 즉 범주 탐지는 "다중 라벨 문장 분류" 문제다.
- 최근에는 범주를 감성·용어와 묶어 한 번에 뽑는 [복합 ABSA 과제](#compound-absa-tasks)와 LLM 생성 방식이 많다(일반적 설명).
- 실무 팁(해석): 범주 목록은 데이터셋마다 다르므로, 우리 업무용 목록을 먼저 정의하고 "기타"를 둔다. 너무 잘게 쪼개면 라벨링 일관성이 떨어진다.

## 그림으로 보기
```mermaid
flowchart LR
    S["리뷰 문장"] --> T["측면 용어<br/>sake list"]
    S --> C["측면 범주<br/>drinks#style_options"]
    S --> P["극성<br/>긍정"]
    L["미리 정한 범주 목록"] --> C
```

```mermaid
flowchart TB
    E["개체 E"] --> R["식당: 음식·서비스·분위기"]
    A["속성 A"] --> Q["품질·가격·전반"]
    R --> X["E#A 쌍: FOOD#QUALITY"]
    Q --> X
```

## 예시
- 호텔 리뷰 "방은 깨끗한데 프런트 직원이 불친절": ROOMS#CLEANLINESS 긍정, SERVICE#GENERAL 부정.
- LLM 프롬프트: "다음 리뷰에서 [음식, 서비스, 가격, 분위기, 기타] 중 해당 범주와 각 감성을 JSON으로" — [LLM JSON 추출](#llm-json-extraction)로 받으면 집계가 쉽다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [측면 용어](#aspect-term-extraction) | 문장 속 실제 표현. 범주는 고정 목록의 라벨 |
| [측면 기반 감성 분석](#aspect-based-sentiment) | 범주는 그 네 요소 중 하나 |
| 주제 분류 | 문서 전체 한 주제. 범주는 문장 안 여러 의견에 각각 붙음 |
| [복합 ABSA 과제](#compound-absa-tasks) | 범주와 다른 요소를 함께 예측 |

## 더 읽을거리
- [SemEval-2016 Task 5: ABSA (Pontiki 등)](https://aclanthology.org/S16-1002/) — E#A 범주 정의·데이터·기준선의 1차 출처
- [ABSA 서베이 (Zhang 등, 2022)](https://arxiv.org/abs/2203.01054) — 네 요소 정의와 복합 과제 분류
