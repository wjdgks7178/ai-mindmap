# FLAN

> FLAN(Finetuned LAnguage Net)은 Google이 **여러 NLP 과제를 자연어 지시 템플릿으로 바꿔 한꺼번에 미세조정(지시 튜닝)**해, 처음 보는 과제도 지시만으로 풀게 만든 방법과 모델 계열이다. 이후 Flan-T5·Flan-PaLM과 Flan Collection으로 확장됐다.

## 쉽게 말하면
학생에게 수십 가지 과목의 문제를 "다음 문장의 감정을 분류하세요" 같은 **지시문 형태**로 많이 풀게 하면, 처음 보는 과목의 문제도 지시문만 읽고 푸는 능력이 길러진다. 문제 종류가 많고 지시문이 다양할수록 일반 풀이 능력이 커진다.

## 자세히
(FLAN arXiv 2109.01652, Flan-PaLM/T5 arXiv 2210.11416, Flan Collection arXiv 2301.13688 초록 직접 읽음, 2026-12-11. 수치는 각 논문 보고.)
- **원조 FLAN(Wei 외, 2021, "Finetuned Language Models Are Zero-Shot Learners")**: 1,370억 파라미터 모델을 **60개가 넘는 NLP 과제**로 지시 튜닝하고 **보지 못한 과제 유형**에서 평가. 미튜닝 기반 모델보다 크게 향상됐고 **제로샷 175B GPT-3를 25개 평가 과제 중 20개에서 앞섰다.** ANLI·RTE·BoolQ·AI2-ARC·OpenbookQA·StoryCloze에서는 퓨샷 GPT-3도 큰 차로 앞섰다. 제거 실험은 **튜닝 데이터셋 수, 모델 규모, 자연어 지시 사용**이 핵심이라고 한다.
- **확장(Chung 외, 2022, "Scaling Instruction-Finetuned Language Models")**: 과제 수·모델 크기·**연쇄사고(CoT) 데이터** 세 요인을 확장. **1.8K개 과제**로 튜닝한 Flan-PaLM 540B가 기반 PaLM 540B보다 평균 **9.4%** 높고, 5샷 MMLU **75.2%**를 기록했다. 공개된 **Flan-T5** 체크포인트는 퓨샷에서 훨씬 큰 PaLM 62B에 견줄 만한 성능을 보였다.
- **Flan Collection(Longpre 외, 2023)**: 설계 요소 분석. **제로샷·퓨샷·CoT 프롬프트를 섞어** 학습하면 모든 평가 설정에서 **2% 이상** 향상, **과제 균형 맞추기와 데이터 풍부화**는 "간과되지만 결정적", Flan-T5는 기존 연구보다 약 3~17% 이상 앞섰다. 단일 하위 과제에서는 T5보다 **빠르게 더 높은 성능**에 수렴해 더 나은 시작 체크포인트로 쓰인다. Flan 2022 데이터셋·템플릿·방법을 공개.
- **지시 데이터셋 관점**: FLAN은 기존 NLP 데이터셋을 **지시 템플릿으로 재포장**한 사례다. 사람이 새로 쓴 지시 데이터(예: Dolly류)와 달리 학계 데이터셋을 변환·혼합했고, 이는 [지시 데이터셋](#instruction-dataset)의 한 갈래다.
- **한계(일반)**: 템플릿화된 과제 위주라 자연스러운 대화·창의적 요청 품질은 사람이 쓴 지시 데이터·선호 학습(RLHF)이 보완한다. 평가 과제와 학습 과제의 겹침(오염)을 주의.
- **오늘의 쓰임**: Flan-T5는 소형·오픈 모델로 분류·요약·QA의 베이스라인과 미세조정 시작점으로 여전히 쓰인다(일반 지식). 최신 대형 모델의 지시 이행은 더 큰 데이터와 후속 학습 단계를 거친다.

## 그림으로 보기
```mermaid
flowchart LR
  D["60+ NLP 데이터셋"] --> T["지시 템플릿으로 변환"]
  T --> F["지시 튜닝<br/>미세조정"]
  F --> M["FLAN 모델"]
  M --> Z["처음 보는 과제를 지시만으로 해결"]
```
```mermaid
flowchart TD
  S1["FLAN 2021<br/>60+ 과제 137B"] --> S2["Flan-PaLM 2022<br/>1.8K 과제·CoT"]
  S2 --> S3["Flan Collection 2023<br/>혼합 프롬프트·균형"]
  S3 --> S4["Flan-T5 공개 체크포인트"]
```

## 예시
- 감정 분류 데이터셋을 "다음 리뷰는 긍정인가 부정인가? 리뷰: …" 같은 여러 템플릿으로 변환해 학습.
- 실습: `google/flan-t5-base`로 "다음을 한 문장으로 요약하라: …" 지시를 주어 제로샷 요약을 시험.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| FLAN | 학계 NLP 데이터셋을 지시로 변환한 지시 튜닝 |
| [지시 데이터셋](#instruction-dataset) | 지시-응답 데이터 전반 |
| RLHF | 사람 선호로 정렬하는 별도 학습 단계 |
| 일반 미세조정 | 한 과제용. 지시 튜닝은 다과제·일반화 목적 |

## 더 읽을거리
- [Finetuned Language Models Are Zero-Shot Learners (arXiv 2109.01652)](https://arxiv.org/abs/2109.01652) — 원조 FLAN, 초록 직접 읽음.
- [Scaling Instruction-Finetuned Language Models (arXiv 2210.11416)](https://arxiv.org/abs/2210.11416) — Flan-PaLM·Flan-T5, 초록 직접 읽음.
- [The Flan Collection (arXiv 2301.13688)](https://arxiv.org/abs/2301.13688) — 설계 요소, 초록 직접 읽음.
