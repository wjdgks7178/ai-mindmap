# 작업 접두어

> 입력 앞에 "translate English to German:"처럼 과제를 알리는 문구를 붙여, 하나의 모델이 여러 과제를 구분해 수행하게 하는 방법(T5).

## 쉽게 말하면
같은 직원에게 일을 시킬 때 메모 맨 위에 "[번역]", "[요약]"이라고 적어 주는 것과 같습니다. 모델은 맨 앞 표지를 보고 "아, 번역하라는 거구나"를 알아차립니다.

## 자세히
- **출처**: T5 논문(Raffel 외, arXiv 1910.10683, PDF 본문 확인). 모든 과제를 텍스트→텍스트로 다루며 사전학습과 미세조정 모두 같은 목적함수(최대우도, teacher forcing)를 씁니다. **어떤 과제를 할지 알리기 위해 입력 시퀀스 앞에 과제별 (텍스트) 접두어를 붙입니다**.
- **예시(논문 그림 1)**: `translate English to German: That is good.` → `Das ist gut.` / `cola sentence: The course is jumping well.` → `not acceptable` / `summarize: state authorities dispatched emergency crews tuesday ...` → 요약문 / `stsb sentence1: ... sentence2: ...` → `3.8`.
- **분류 과제**: 모델이 라벨에 해당하는 단어 하나를 출력합니다. MNLI는 `mnli premise: ... hypothesis: ...` 형태로, 출력은 entailment·contradiction·neutral. 라벨 집합 밖의 단어(예: "hamburger")를 내면 항상 틀린 것으로 센다(논문은 그런 일이 관찰되지 않았다고 함).
- **접두어는 하이퍼파라미터**: 논문은 접두어 문구를 바꿔도 영향이 제한적이어서 문구 선택 실험은 크게 하지 않았다고 적습니다.
- **오늘의 프롬프트와의 관계**: 지시문으로 과제를 지정하는 LLM 프롬프트의 원형으로 볼 수 있습니다. 다만 T5의 접두어는 **학습 때 사용한 고정 표지**이고, 오늘의 LLM은 자유로운 자연어 지시를 이해하도록 지시 미세조정됩니다([Flan-T5](#flan-t5), [decaNLP](#decanlp)).

## 그림으로 보기
```mermaid
flowchart LR
    P["접두어: translate English to German:"] --> I["입력 문장"] --> M["T5"] --> O["Das ist gut."]
```

```mermaid
flowchart TD
    M["하나의 T5 모델"] --> A["translate ...: → 번역"]
    M --> B["summarize: → 요약"]
    M --> C["cola sentence: → 문법 판정"]
    M --> D["stsb ...: → 유사도 점수"]
```

## 예시
- `summarize: ...` 뒤에 기사를 붙이면 요약, `translate English to German: ...`이면 번역.
- 교육: "프롬프트 맨 앞 지시문이 하는 일"의 역사적 출발점을 보여 주는 사례.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 작업 접두어 | 학습 때 쓴 과제 표지(T5) |
| 시스템 프롬프트 | 챗 모델의 역할·규칙 지시(자연어) |
| [스팬 오염](#span-corruption) | 사전학습 목표. 접두어는 과제 지정 방식 |
| 프롬프트 튜닝 | 학습되는 연속 벡터로 과제를 지정(다른 방식) |

## 더 읽을거리
- [Exploring the Limits of Transfer Learning with a Unified Text-to-Text Transformer (arXiv 1910.10683)](https://arxiv.org/abs/1910.10683) — 3장의 입력·출력 형식 설명(PDF 확인).
