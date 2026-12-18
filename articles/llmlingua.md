# LLMLingua 프롬프트 압축

> 작은 언어 모델을 이용해 **긴 프롬프트에서 덜 중요한 토큰을 걷어 내** 비용과 지연을 줄이는 Microsoft의 프롬프트 압축 방법(EMNLP 2023). 논문은 성능 손실이 적은 채로 **최대 20배 압축**을 주장한다.

## 쉽게 말하면
긴 회의록을 전보로 보낸다고 해 보자. 조사와 반복 표현을 지워도 핵심 단어만 남으면 읽는 사람은 뜻을 알아챈다. LLMLingua는 이 "전보 만들기"를 기계가 하는 도구다. 다만 너무 줄이면 글자가 깨질 수 있어 압축률과 품질의 균형이 관건이다.

## 자세히
(arXiv 2310.05736 초록과 GitHub README를 2026-12-18에 열어 읽음)
- **방식(초록 기준)**: 거칠게 → 정교하게 압축하는 coarse-to-fine, 압축률이 높아도 의미를 지키려는 **예산 조절기(budget controller)**, 남은 토큰들의 상호 의존을 고려하는 **토큰 단위 반복 압축**, 모델 분포를 맞추는 **지시 튜닝**. 평가는 GSM8K·BBH·ShareGPT·Arxiv-March23.
- **README 설명**: GPT2-small이나 LLaMA-7B 같은 소형 모델로 비필수 토큰을 쳐낸다.
- **변형**
  - **LLMLingua**(EMNLP 2023): 원본.
  - **LongLLMLingua**(ACL 2024): 긴 문맥·RAG용. "중간에서 잃어버림" 완화, 토큰 약 1/4로 RAG 성능 최대 21.4% 향상을 주장.
  - **LLMLingua-2**(ACL 2024 Findings): GPT-4로 증류한 데이터로 학습한 BERT급 분류기. 작업 무관, LLMLingua보다 3~6배 빠르다고 설명.
  - **SecurityLingua**(CoLM 2025): 압축으로 탈옥 시도의 의도를 드러내는 방어용.
- **사용**: `pip install llmlingua` 후 `PromptCompressor().compress_prompt(prompt, target_token=200)`. LLMLingua-2는 `use_llmlingua2=True`.
- **주의**: README 예시 출력에도 깨진 단어가 보인다. "손실 최소"는 과제에 따라 다르다. 수치는 저자 측 주장이며 이번에 독립 검증하지 않았다.

## 그림으로 보기
```mermaid
flowchart LR
    P["긴 프롬프트<br/>2365 토큰"] --> C["소형 모델이<br/>중요도 판단"]
    C --> K["덜 중요한 토큰 제거"]
    K --> S["압축 프롬프트<br/>211 토큰"]
    S --> L["큰 LLM 호출<br/>비용·지연 감소"]
```
```mermaid
flowchart TD
    A["LLMLingua"] --> B["LongLLMLingua<br/>긴 문맥·RAG"]
    A --> C["LLMLingua-2<br/>분류기 방식·빠름"]
    A --> D["SecurityLingua<br/>탈옥 의도 탐지"]
```

## 예시
- 검색된 문서 20개를 그대로 넣는 RAG 챗봇에서, 질문과 무관한 문장을 줄여 컨텍스트 비용을 줄인다.
- 사내 회의록 요약 파이프라인에 LLMLingua-2를 넣어 전처리(README는 MeetingBank 체크포인트 예시를 든다).
- 교육 포인트: "토큰 = 비용"을 이해시킨 뒤, 프롬프트를 사람이 줄이는 법과 기계가 줄이는 법을 비교.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| LLMLingua | 토큰을 **삭제**해 압축(원문 일부가 사라짐) |
| [대화 요약](#history-summarization) | 문장으로 **다시 쓰기** |
| [프롬프트 캐싱](#prompt-caching) | 내용은 그대로 두고 반복 비용만 할인 |
| [한국어 프롬프트 압축](#prompt-compression-ko) | 사람이 손으로 줄이는 실무 요령 |

## 더 읽을거리
- [LLMLingua 논문 (arXiv 2310.05736)](https://arxiv.org/abs/2310.05736) — 방식·20배 압축 주장·EMNLP 2023 확인.
- [microsoft/LLMLingua (GitHub)](https://github.com/microsoft/LLMLingua) — 변형·설치·사용 예와 예시 출력의 한계를 확인.
