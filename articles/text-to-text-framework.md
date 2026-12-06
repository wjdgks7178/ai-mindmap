# 텍스트-투-텍스트 틀

> 번역·요약·질의응답·분류 등 모든 언어 과제를 "글자 입력 → 글자 출력" 하나의 형식으로 바꿔, 같은 모델·같은 손실·같은 설정으로 처리하게 하는 방식. 2019년 Google의 T5가 대표한다(Raffel 등).

## 쉽게 말하면
과목마다 다른 시험지 대신 모든 문제를 "질문 한 줄 → 답 한 줄"의 같은 양식으로 통일한 것이다. 문제 앞에 "번역:" "요약:" 같은 머리말을 붙이면 같은 학생(모델)이 어느 과목이든 푼다.

## 자세히
- **핵심 아이디어**: 논문은 모든 텍스트 기반 언어 문제를 텍스트-투-텍스트 형식으로 바꾼다고 말한다. Google 블로그(2020-02-24, Roberts·Raffel)는 이로써 어떤 NLP 과제에도 같은 모델·손실 함수·하이퍼파라미터를 쓸 수 있다고 설명한다. 회귀도 숫자를 문자열로 출력하게 해 처리한다.
- **작업 접두어(논문 그림 1)**: 입력 앞에 과제 이름을 붙인다.
  - `translate English to German: That is good.` → `Das ist gut.`
  - `cola sentence: The course is jumping well.` → `not acceptable`
  - `stsb sentence1: ... sentence2: ...` → `3.8`(문장 유사도를 숫자 문자열로)
  - `summarize: state authorities dispatched ...` → 요약문
- **C4**: 논문은 2019년 4월 웹 추출 텍스트를 필터링해 약 750GB의 "Colossal Clean Crawled Corpus"를 만들어 공개했다. 블로그는 위키백과보다 두 자릿수(100배) 크다고 한다.
- **체계적 비교**: 사전학습 목표, 구조, 비지도 데이터셋, 전이 방식을 수십 개 과제에서 비교한 뒤 규모와 C4를 합쳐 요약·질의응답·분류 등 여러 벤치마크에서 최고 성능을 냈다고 보고한다. 가장 큰 모델은 110억 파라미터였고 SuperGLUE에서 인간에 가까운 점수를 냈다(수치는 블로그에 없음).
- **구조**: 인코더-디코더 트랜스포머를 쓰고 입력 접두어에는 완전 가시 마스킹을 적용한다.
- **의의**: "모든 것을 텍스트 생성으로"라는 발상은 이후 대형 언어 모델과 지시 따르기의 기반 사고방식과 이어진다(일반적 해석).
- **한계**: 분류도 단어를 생성하므로 허용된 라벨이 아닌 문자열이 나올 수 있고, 평가 시 처리가 필요하다.

## 그림으로 보기
```mermaid
flowchart LR
    A["접두어 + 입력 글"] --> T5["하나의 모델 T5"] --> B["출력 글"]
    A1["translate English to German: ..."] --> T5
    A2["summarize: ..."] --> T5
    A3["cola sentence: ..."] --> T5
```

```mermaid
flowchart TB
    O["기존: 과제마다 다른 출력층"] --> N["텍스트-투-텍스트: 출력층·손실 통일"]
```

## 예시
```python
from transformers import T5ForConditionalGeneration, T5Tokenizer
tok = T5Tokenizer.from_pretrained("t5-small")
model = T5ForConditionalGeneration.from_pretrained("t5-small")
ids = tok("translate English to German: That is good.", return_tensors="pt").input_ids
print(tok.decode(model.generate(ids)[0], skip_special_tokens=True))
```
(Hugging Face에서 T5를 쓰는 전형적 방식. 모델명은 환경에 맞게 조정.)
- 교육: 같은 AI에게 "번역:", "요약:", "감정:" 접두어만 바꿔 여러 업무를 시켜 보게 한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 텍스트-투-텍스트 틀 | 모든 과제를 글→글로 통일 |
| [T5](#t5) | 이 틀을 적용한 모델 |
| [인코더-디코더](#encoder-decoder) | T5가 쓰는 구조 |
| [인컨텍스트 학습](#in-context-learning) | 프롬프트로 과제를 지정, 미세조정 없이도 가능 |
| [전이 학습](#transfer-learning) | 사전학습→과제 적용의 큰 틀 |

## 더 읽을거리
- [Exploring the Limits of Transfer Learning with a Unified Text-to-Text Transformer (arXiv 1910.10683)](https://arxiv.org/abs/1910.10683) — 원 논문(본문에서 접두어·C4 직접 확인).
- [Exploring Transfer Learning with T5 (Google Research 블로그, 2020-02-24)](https://research.google/blog/exploring-transfer-learning-with-t5-the-text-to-text-transfer-transformer/) — 개요.
