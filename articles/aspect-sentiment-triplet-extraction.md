# 측면 감성 삼중항 추출(ASTE)

> 리뷰 문장에서 **(측면, 극성, 의견 표현)** 세 가지를 한 묶음으로 뽑는 과제. "Waiters are very friendly and the pasta is simply average"에서 ('Waiters', 긍정, 'friendly')가 삼중항이다. 단순히 "무엇이, 어떻게"를 넘어 **"왜 그렇게 평가했는가(의견 근거)"** 까지 찾는다.

## 쉽게 말하면
기존 분석은 "음식: 긍정"까지만 알려 줬다. ASTE는 "음식: 긍정, **이유: 신선하다는 표현**"까지 묶어 준다. 고객의 불만이 **어떤 말 때문에** 나왔는지 원문 표현과 함께 보여 줘 실무 조치에 바로 쓸 수 있다.

## 자세히
(Peng 외 「Knowing What, How and Why」 arXiv 1911.01616 초록과 SemEval-2014 과제 정의를 직접 읽고 정리. 2027-01-01. 수치·데이터셋 이름은 초록에 없어 이 글에서 다루지 않는다.)
- **과제 정의**: ASTE는 ABSA의 새 하위 과제로 제안됐다(AAAI 2020 채택, 2019-11 arXiv). 시스템은 **(What, How, Why)** 삼중항을 뽑는다: **대상 측면**(What), **감성 극성**(How), **의견 근거**(Why). 예: ('Waiters', positive, 'friendly').
- **논문의 두 단계 틀**: 1단계에서 **측면·극성·의견 근거를 하나의 통합 모델로 함께 예측**하고, 2단계에서 **예측된 측면과 의견 근거를 짝지어 삼중항**을 만든다. 저자들은 관련 최신 방법을 적응시킨 **강한 기준선들보다 낫다**고 보고하고 새 과제의 **벤치마크**를 제시했다.
- **왜 필요한가**: SemEval-2014의 분해(SB1 용어 추출, SB2 극성)는 **의견 표현 자체**를 출력하지 않는다. 한 문장에 여러 측면과 의견이 있을 때 "어느 의견이 어느 측면에 대한 것인가"의 **짝짓기**가 핵심 난제다("Waiters are very friendly and the pasta is simply average" — friendly↔Waiters, average↔pasta).
- **오늘의 구현(일반 원칙)**: LLM 프롬프트로 (측면, 의견 원문, 극성)을 JSON 배열로 받고([퍼샷 추출 프롬프트](#few-shot-extraction-prompt)), 출력은 스키마로 고정한다([enum 제약 출력](#enum-constrained-output)). TopicImpact의 의견 단위(라벨·발췌·점수)는 **삼중항과 같은 계열**의 구조다([의견 단위](#opinion-unit)).
- **평가(일반 원칙)**: 삼중항 **전체가 정확히 일치**해야 정답으로 치는 엄격한 F1을 많이 쓴다. 부분 일치를 어떻게 다룰지 보고서에 명시해야 한다.

## 그림으로 보기
```mermaid
flowchart LR
  S["Waiters are very friendly and the pasta is simply average"] --> E["추출"]
  E --> T1["(Waiters, 긍정, friendly)"]
  E --> T2["(pasta, 중립, average)"]
```
```mermaid
flowchart TD
  A["1단계: 측면·극성·의견 근거를<br/>통합 모델로 예측"] --> B["2단계: 측면과 의견을 짝지어<br/>삼중항 구성"]
  B --> C["삼중항 목록"]
```

## 예시
- 호텔 리뷰: ('프런트', 부정, '오래 기다렸다'), ('조식', 긍정, '종류가 많다')처럼 원문 근거를 붙여 담당 부서에 전달.
- 교육: 문장 5개에서 측면과 의견을 직접 표시하고 서로 올바르게 연결하는 실습.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| ASTE | (측면, 극성, 의견 근거) 삼중항 |
| [측면 용어 극성](#aspect-term-polarity) | 주어진 용어의 극성만 |
| [측면 범주 극성](#aspect-category-polarity) | 범주 단위 극성 |
| [의견 단위](#opinion-unit) | 라벨·발췌·점수 구조(LLM 기반) |
| 측면 의견 쌍 추출 | 극성 없이 (측면, 의견) 쌍만 |

## 더 읽을거리
- [Knowing What, How and Why: A Near Complete Solution for Aspect-based Sentiment Analysis (arXiv 1911.01616)](https://arxiv.org/abs/1911.01616) — ASTE 정의와 2단계 틀(초록 읽음).
- [SemEval-2014 Task 4 (ACL Anthology)](https://aclanthology.org/S14-2004/) — ABSA 기본 과제(PDF 직접 읽음).
