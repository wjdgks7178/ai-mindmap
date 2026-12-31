# 제로샷 분류

> 학습 때 본 적 없는 클래스(라벨)를 예측하는 작업. 후보 라벨 목록만 주면 모델이 각 라벨에 점수를 매겨 고른다.

## 쉽게 말하면
"이 문의는 '배송', '환불', '기술지원' 중 어디에 해당할까요?"처럼 새 분류 체계를 즉석에서 주어도, 별도의 학습 없이 모델이 판단하는 방식입니다. 분류기를 새로 훈련할 데이터가 없을 때 시작하기에 좋습니다.

## 자세히
(Hugging Face 과제 페이지)
- **정의**: "학습 중 모델이 보지 못한 클래스를 예측하는 작업." 사전학습 언어 모델을 활용하는 전이학습의 한 형태이며 라벨 데이터가 적을 때 특히 유용합니다.
- **후보 라벨**: 입력 텍스트가 속할 수 있는 클래스 목록을 모델에 주면 라벨별 점수를 반환합니다. 페이지 예: "Dune is the best movie ever."에 CINEMA·ART·MUSIC을 주면 CINEMA가 0.900으로 최고.
- **파이프라인 코드(페이지 예)**:
  ```python
  from transformers import pipeline
  pipe = pipeline(model="facebook/bart-large-mnli")
  pipe("I have a problem with my iphone that needs to be resolved asap!",
       candidate_labels=["urgent", "not urgent", "phone", "tablet", "computer"])
  ```
  결과에서 "urgent"(0.504)와 "phone"(0.479)이 높은 점수.
- **대표 모델**: facebook/bart-large-mnli(약 0.4B 파라미터, 자연어 추론 계열 MultiNLI 데이터로 학습된 모델). 다국어·최신 계열로 ModernBERT-large-zeroshot-v2.0, gliclass-modern-base-v2.0-init도 소개됩니다.
- **동작 원리**: NLI 모델이 "텍스트(전제)가 '이 글은 ○○에 관한 것이다'(가설)를 함의하는가"를 라벨마다 판정한다고 알려져 있으나 이번 페이지에는 설명이 없어 일반 지식에 의존한다.
- **한계**: 라벨 이름을 어떻게 짓느냐에 따라 점수가 달라질 수 있고, 라벨이 서로 겹치면(위 예의 urgent와 phone) 단일 선택이 어렵습니다. 엄밀한 서비스에는 소량의 골드 데이터로 정확도를 점검해야 합니다([골드 스탠더드](#gold-standard-set)).
- **LLM 시대**: 프롬프트에 후보 라벨을 적어 분류시키는 방식이 같은 역할을 합니다(일반 설명). [텍스트-투-텍스트 틀](#text-to-text-framework)의 사고와 이어집니다.

## 그림으로 보기
```mermaid
flowchart LR
    T["입력 텍스트"] --> M["제로샷 모델"]
    L["후보 라벨 목록"] --> M
    M --> S["라벨별 점수"] --> P["최고 점수 라벨"]
```

```mermaid
flowchart TD
    A["학습된 분류기: 정해진 라벨만 예측"]
    B["제로샷 분류: 실행 시 라벨을 지정"]
```

## 예시
- 고객 문의 메일을 "긴급 / 일반 / 스팸"으로 분류하되 사전에 학습 데이터를 만들지 않음.
- 교육: 라벨링 비용 없이 분류 체계를 시험해 보고, 정확도가 부족하면 소량 데이터로 미세조정하는 단계적 접근을 소개.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 제로샷 분류 | 예시 없이 후보 라벨만 제공 |
| 퓨샷 분류 | 라벨당 소수의 예시를 제공 |
| 미세조정 분류기 | 라벨 데이터로 학습해 고정 라벨 예측 |
| [작업 접두어](#task-prefix) | 모델에게 과제를 알리는 학습 시의 문구 |

## 더 읽을거리
- [Zero-Shot Classification (Hugging Face Tasks)](https://huggingface.co/tasks/zero-shot-classification) — 정의·후보 라벨·파이프라인 예시.
