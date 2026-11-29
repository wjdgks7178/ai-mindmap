# UltraRM

> UltraFeedback으로 LLaMA2-13B를 미세조정한 오픈소스 보상 모델이다. 두 응답 중 사람이 더 선호할 쪽을 맞히는 정확도에서 공개 보상 모델들을 앞섰다(2023, 논문 보고).

## 쉽게 말하면
GPT-4가 채점한 방대한 성적표를 보고 "이 답안이 더 좋다"를 따라서 맞히는 채점 학생을 길러 낸 것이다. 이 채점 학생은 이제 새 답안 16개 중 가장 좋은 것을 골라 줄 수 있다.

## 자세히
(Cui 외, UltraFeedback 논문 arXiv 2310.01377 3.1절·3.2절, 표 2를 PDF에서 직접 확인.)
- **구성**: LLaMA2-13B 기반. UltraFeedback에 Stanford SHP 등 공개 선호 데이터를 섞은 버전과 UltraFeedback만으로 학습한 버전(UltraRM-UF), 세부 점수 대신 전체 점수로 학습한 버전(UltraRM-Overall) 등 세 가지를 비교했다.
- **평가 방법**: 사람이 주석한 선호 데이터 4종(Anthropic HH Helpful, OpenAI WebGPT, OpenAI Summarization, Stanford SHP)에서 한 프롬프트의 두 응답에 보상을 매겨 어느 쪽이 더 선호됐는지 맞히는 정확도를 잰다.
- **표 2의 정확도(%)**:

| 모델 | HH Helpful | WebGPT | Summ. | SHP | 평균 |
|---|---|---|---|---|---|
| Moss(LLaMA-7B) | 61.3 | 58.1 | 59.0 | 54.6 | 58.3 |
| OASST(DeBERTa-v3) | 67.6 | - | 71.8 | 53.9 | - |
| UltraRM | 71.0 | 65.2 | 74.0 | 73.7 | 71.0 |
| UltraRM, UltraFeedback만 | 66.7 | 65.1 | 66.8 | 68.4 | 66.8 |
| UltraRM, 전체 점수만 | 71.0 | 62.0 | 73.0 | 73.6 | 69.9 |
| LLaMA2 Helpfulness(70B, 비공개) | 72.0 | - | 75.5 | 80.0 | - |

- **해석**: UltraRM의 평균 71.0은 공개 모델 중 가장 높지만, 비공개이고 5배 이상 큰 LLaMA2 70B 보상 모델에는 일부 데이터에서 뒤진다(저자들도 공개 모델 중 최고라고 한정함).
- **세부 점수 효과**: 전체 점수만 쓴 버전은 WebGPT에서 62.0으로 뒤처졌다. 논문은 이를 세부 점수(4관점)가 일관성에 기여한 증거로 해석한다.
- **best-of-n 효과(그림 2)**: AlpacaEval에서 UltraLM-13B 한 번 샘플링 승률 76.53%, best-of-2 84.64%, best-of-16 91.54%(UltraRM이 고른 응답, 기준은 text-davinci-003 대비, 심판은 GPT-4).
- **주의**: 평가 데이터 일부는 훈련에 쓰인 선호 데이터와 성격이 비슷해 외부 일반화 증거로는 제한적이다. 보상 모델 정확도가 높다고 안전하다는 뜻은 아니다([점수 보상 해킹](#reward-hacking-safety-score)).

## 그림으로 보기
```mermaid
flowchart LR
  U["UltraFeedback + 공개 선호 데이터"] --> T["LLaMA2-13B 미세조정"] --> R["UltraRM"]
  R --> B["best-of-n 선택"]
  R --> P["PPO 보상"]
```
```mermaid
flowchart TD
  A["두 응답"] --> S["보상 점수 계산"] --> C{"어느 쪽이 높나"} --> D["사람 선호와 비교해 정확도"]
```

## 예시
- 사내 요약 모델이 여러 후보를 만들 때 소형 보상 모델로 점수를 매겨 가장 높은 요약을 고르는 best-of-4부터 시험한다.
- 교육 활용: "AI 채점기를 어떻게 평가하나"를 선호 일치 정확도로 설명한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| UltraRM | 점수를 매기는 보상 모델 |
| UltraLM | 이 보상 모델로 개선한 대화 모델 |
| [보상 모델 학습](#reward-model-training) | 보상 모델을 만드는 일반 방법 |

## 더 읽을거리
- [UltraFeedback (arXiv 2310.01377)](https://arxiv.org/abs/2310.01377) — 3.1절 보상 모델링, 표 2, 그림 2.
