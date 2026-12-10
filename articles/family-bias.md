# 계열 편향

> 같은 **모델 계열(제공자·학습 방식)** 이 만든 응답을 판정자가 더 좋게 평가하는 경향. 자기 선호 편향이 계열 단위로 확장된 형태로 볼 수 있다.

## 쉽게 말하면
같은 학교 출신 심사위원이 같은 학교 지원자에게 후한 점수를 주는 것과 비슷하다.

## 자세히
(Zheng 등 MT-Bench 논문 초록은 "self-enhancement bias"를 편향 목록에 든다. "계열" 단위 일반화는 이 지도의 해석이며 원문에서 직접 확인한 것은 아니다.)
- 확인된 것: LLM 판정자에는 위치·장황함·자기 강화(self-enhancement) 편향이 있다.
- Panickssery 등은 모델이 자신의 출력을 알아보는 능력(self-recognition)이 자기 선호와 선형 상관임을 보였다. 같은 계열의 출력은 알아보기 쉬울 가능성이 있다(추정).
- 완화(일반 원칙): 서로 다른 계열 판정자 여러 명 → [다중 판정자 합의](#multi-judge-consensus).
- 리더보드에서 같은 제공자 모델끼리 비교할 때 특히 주의한다.

## 그림으로 보기
```mermaid
flowchart TD
  G["모델 계열 A 출력"] --> J["계열 A 판정자"]
  J --> H["점수 과대 가능"]
```

## 예시
판정자를 A사·B사·C사 모델로 돌려 평균하고 계열별 편차를 본다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 자기 선호 | 자기 출력 선호 |
| 계열 편향 | 같은 계열 출력 선호(가설) |

## 더 읽을거리
- [Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena (arXiv 2306.05685)](https://arxiv.org/abs/2306.05685) — 초록 직접 읽음.
- [LLM Evaluators Recognize and Favor Their Own Generations (arXiv 2404.13076)](https://arxiv.org/abs/2404.13076) — 초록 직접 읽음.
