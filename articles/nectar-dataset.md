# Nectar 데이터셋

> Nectar는 UC Berkeley 연구진(berkeley-nest)이 공개한 **7개 응답을 GPT-4로 순위 매긴 선호 데이터셋**이다. 프롬프트 약 18만 개마다 모델 응답 7개가 붙어 쌍대 비교로 환산하면 약 380만 건이다. 보상 모델·선호 학습용으로 쓴다.

## 쉽게 말하면
요리 심사에서 "A가 B보다 낫다"를 한 번씩 묻는 대신, 한 문제에 일곱 접시를 늘어놓고 심사위원(GPT-4)에게 1등부터 7등까지 줄 세우게 한 기록이다. 일곱 줄 순위 하나에서 비교 쌍이 21개 나오므로 데이터가 크게 불어난다.

## 자세히
(Hugging Face 데이터셋 카드를 직접 읽었다. 카드 기준이며 라이선스·사용 조건은 반드시 원문에서 확인한다.)
- **규모(카드)**: 프롬프트 약 **182,954개**, 각각 **7개 응답**, 쌍대 비교로 환산하면 약 **380만 건**. 저장소는 Parquet 약 518MB.
- **만든 방법(카드)**: 여러 출처에서 모은 프롬프트를 묶고, **40자보다 길고 응답이 둘 이상 있는** 것을 남겼다. 응답은 GPT-4, GPT-4-0613, GPT-3.5-turbo, GPT-3.5-turbo-instruct, Llama-2-7B-chat, Mistral-7B-Instruct 등과 기존 데이터셋에서 모았고, **GPT-4가 7개 응답을 최상→최하로 순위**를 매겼다.
- **프롬프트 출처(카드)**: lmsys-chat-1M, ShareGPT, Anthropic HH-RLHF, UltraFeedback, Evol-Instruct, Flan.
- **순위 기준(카드)**: 먼저 **무해성**을 보고, **선의의 프롬프트**에서는 유용성을 주로 가중한다.
- **열(카드)**: `prompt`, `answers`(각 `answer`·`model`·`rank`), `turns`, `num_response`, `source`, `good_natured`.
- **한계·주의(카드)**: 안전하지 않거나 불쾌한 내용이 있을 수 있다. `good_natured`는 **GPT-4가 붙인 근사 라벨**이다. 라이선스는 Apache-2.0으로 표기되나 "OpenAI와 경쟁하는 데 쓰지 말 것" 조건과 LLaMA 라이선스·OpenAI 약관·ShareGPT 개인정보 관행의 제약이 있는 **비상업 연구 프리뷰**라고도 설명한다. 공개 시점에는 논문·코드가 "준비 중"이었다.
- **이 지도에서의 용도**: 라우터 학습 데이터를 늘리는 [LLM 판정자 기반 증강](#judge-labeled-augmentation)의 사례다. GPT-4 판정이므로 [판정자 편향](#judge-self-preference)(자기 계열 선호·장황함 등)이 라벨에 섞일 수 있다(일반 원칙).

## 그림으로 보기
```mermaid
flowchart LR
  P["프롬프트 18만 개<br/>lmsys·ShareGPT·HH-RLHF 등"] --> A["모델 7종 응답"]
  A --> G["GPT-4가 1~7위 순위"]
  G --> D["Nectar: 쌍대 비교 약 380만"]
```
```mermaid
flowchart TD
  U["사용 전 확인"] --> U1["라이선스·경쟁 금지 조건"]
  U --> U2["유해 내용 포함 여부"]
  U --> U3["판정자(GPT-4) 편향"]
```

## 예시
- 사내 보상 모델 실험에서 Nectar의 `answers`를 순위로 읽어 상위 응답을 chosen, 하위 응답을 rejected로 하는 쌍을 만든다(라이선스 조건 확인 후).
- 교육 소재: 7개 순위에서 쌍 수가 7×6/2=21개임을 계산하고 18만 프롬프트가 380만 쌍에 가깝다는 것을 확인한다(182,954×21≈3.84M).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| Nectar | GPT-4가 7개 응답을 순위 매긴 데이터 |
| [UltraFeedback](#ultrafeedback) | 모델 응답에 GPT-4 점수·비평을 붙인 다른 선호 데이터 |
| [Chatbot Arena 선호 데이터](#chatbot-arena-preference-data) | 사람이 투표한 쌍대 선호 |
| [LLM 판정자 기반 증강](#judge-labeled-augmentation) | 이 데이터가 속한 방식 |

## 더 읽을거리
- [berkeley-nest/Nectar — Hugging Face 데이터셋 카드](https://huggingface.co/datasets/berkeley-nest/Nectar) — 구성·라이선스(직접 읽음)
