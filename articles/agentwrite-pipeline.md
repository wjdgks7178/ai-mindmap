# AgentWrite 파이프라인

> 아주 긴 글을 한 번에 쓰게 하지 않고 **먼저 계획(Plan)을 세운 뒤 조각별로 쓰게(Write)** 해서 2만 단어가 넘는 글을 만드는 자동화 파이프라인. 칭화대·Zhipu 연구진의 LongWriter 논문(arXiv 2408.07055, 2024-08)이 제안했다.

## 쉽게 말하면
논문 한 편을 단숨에 써 내려가라고 하면 중간에 지치고 흐름을 잃는다. 그래서 목차(계획)를 먼저 만들고 장별로 나누어 쓴다. AgentWrite는 이 "목차 → 장별 집필"을 AI 에이전트가 자동으로 하게 한 것이다.

## 자세히
(arXiv 초록과 THUDM/LongWriter README를 2026-12-18에 직접 읽음)
- **문제**: 입력은 10만 토큰까지 받는 모델도 **출력은 약 2,000단어를 넘기기 어렵다**. 논문의 통제 실험은 원인을 **지도 미세조정(SFT) 데이터에 긴 출력 예시가 드문 것**으로 본다 — 모델의 유효 출력 길이는 학습에서 본 예시 길이에 묶인다.
- **AgentWrite**: 초장문 생성을 하위 작업으로 쪼개 기성 LLM이 **2만 단어 넘는 일관된 글**을 쓰게 하는 에이전트형 파이프라인. 저장소에서는 `plan.py` → `write.py` 순서로 실행한다(단계 내부 프롬프트는 이번에 확인하지 못했고, 이름 그대로 계획→집필 구조라는 정도만 확인).
- **LongWriter-6k**: AgentWrite로 만든 SFT 예시 **6,000개**(출력 2,000~32,000단어). 이를 학습하면 기존 모델의 출력이 **1만 단어 이상**으로 늘면서 품질이 유지된다고 보고한다.
- **LongBench-Write**: 초장문 생성을 재는 벤치마크. 품질 점수와 길이 점수를 따로 낸다(품질 평가는 GPT-4o 심판).
- **모델**: LongWriter-glm4-9b(논문의 9B-DPO), LongWriter-llama3.1-8b. 9B 모델이 DPO까지 거쳐 LongBench-Write에서 더 큰 사설 모델을 앞섰다고 주장한다. 2025-06-23에는 순수 RL로 학습한 LongWriter-Zero-32B도 공개됐다.
- **한계(해석)**: 조각별 집필은 앞뒤 일관성이 관건이라 [러닝 요약](#running-summary) 같은 기법과 함께 쓴다.

## 그림으로 보기
```mermaid
flowchart TD
    Q["긴 글 요청<br/>예: 2만 단어 보고서"] --> P["Plan: 문단별 주제·분량 계획"]
    P --> W1["Write 1"]
    P --> W2["Write 2"]
    P --> W3["Write N"]
    W1 --> M["이어 붙여 완성"]
    W2 --> M
    W3 --> M
```
```mermaid
flowchart LR
    A["AgentWrite로 긴 출력 데이터 생성"] --> B["LongWriter-6k"]
    B --> C["SFT로 모델 학습"]
    C --> D["모델이 직접 1만 단어 이상 출력"]
```

## 예시
- 사내 연수 교재 5만 자 초안: 목차(계획)를 먼저 확정하고 장별로 생성한 뒤 이어 붙이는 워크플로.
- 연구용: AgentWrite로 긴 출력 학습 데이터를 만들어 소형 모델을 파인튜닝.
- 교육 포인트: "AI는 긴 글을 못 쓴다"가 모델의 한계가 아니라 **학습 데이터의 한계**일 수 있다는 논점.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| AgentWrite | 계획→집필로 긴 글/학습 데이터 생성 |
| [청크 단위 생성](#chunked-generation) | 일반 기법. AgentWrite는 그 구체 사례 |
| [Plan-and-Execute](#plan-and-execute) | 에이전트 일반 패턴 |
| [LongBench-Write](#longbench-write) | 이 모델들을 재는 벤치마크 |

## 더 읽을거리
- [LongWriter 논문 (arXiv 2408.07055)](https://arxiv.org/abs/2408.07055) — 2,000단어 한계의 원인과 AgentWrite·LongWriter-6k를 확인.
- [THUDM/LongWriter (GitHub)](https://github.com/THUDM/LongWriter) — 실행 순서, 모델 목록, LongBench-Write 사용법을 확인.
