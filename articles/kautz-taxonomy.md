# Kautz 분류

> Henry Kautz가 제안한, 신경망과 기호 시스템을 결합하는 방식을 6가지 구조로 나눈 분류.

## 쉽게 말하면
"신경망과 규칙을 섞는다"는 말은 모호하다. 누가 누구를 호출하는지, 데이터는 어디서 어디로 가는지에 따라 6가지로 구분한 지도다. 같은 "뉴로-심볼릭"이어도 설계가 아주 다를 수 있다.

## 자세히
Wikipedia 「Neuro-symbolic AI」 문서가 소개한 분류를 요약한다(원 논문은 직접 확인하지 못했다).
1. **Symbolic[Neuro]**: 기호 기법이 신경 구성요소를 호출. 예: AlphaGo — 몬테카를로 트리 탐색은 기호, 판세 평가는 신경망.
2. **Neuro | Symbolic**: 신경 시스템이 지각 데이터를 기호로 해석하고 기호가 추론. 예: Neuro-Symbolic Concept Learner.
3. **Neuro: Symbolic → Neuro**: 기호 추론이 학습 데이터를 만들거나 라벨링해 신경 모델을 학습.
4. **NeuralSymbolic**: 기호 규칙에서 신경망을 생성. 예: Neural Theorem Prover, Logic Tensor Networks.
5. **Neural[Symbolic]**: 신경망 내부에 기호 추론을 내장.
6. **Symbolic Neuro symbolic**: 기호를 다루는 신경 모델. 예: BERT·GPT-3 같은 LLM.
- 같은 문서는 [AlphaGeometry](#alphageometry) 같은 산업 사례도 든다.
- 이 분류는 설계 대화에서 "우리는 어느 유형인가"를 묻는 어휘로 쓸 수 있다(해석). 총괄은 [뉴로-심볼릭 AI](#neuro-symbolic-ai).
- 관련 배경 문헌으로 d'Avila Garcez와 Lamb의 「Neurosymbolic AI: The 3rd Wave」(arXiv 2012.05876, 2020)는 딥러닝에 지식 표현·추론·설명을 결합하자는 입장을 정리한다.

## 그림으로 보기
```mermaid
flowchart TB
    K["Kautz 6유형"] --> A["1 Symbolic[Neuro]"]
    K --> B["2 Neuro | Symbolic"]
    K --> C["3 Symbolic → Neuro"]
    K --> D["4 NeuralSymbolic"]
    K --> E["5 Neural[Symbolic]"]
    K --> F["6 기호를 다루는 신경 모델"]
```

```mermaid
flowchart LR
    P["AlphaGo"] --> T["트리 탐색 기호가 신경망 호출"]
    S["Neuro-Symbolic Concept Learner"] --> U["신경망이 기호로 변환 후 기호 추론"]
```

## 예시
- 설계 회의: 우리 에이전트는 "LLM이 규칙 엔진을 호출"(유형 1에 가까움)인가 "규칙 엔진이 LLM 학습 데이터를 만듦"(유형 3)인가 분류해 보기.
- 교육: 6유형을 카드로 만들어 사례를 짝짓는 활동.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| Kautz 분류 | 결합 구조의 6유형 |
| [기호주의 대 연결주의](#symbolic-vs-connectionist) | 두 전통의 큰 구분 |
| [뉴로-심볼릭 AI](#neuro-symbolic-ai) | 결합 접근 전체 |

## 더 읽을거리
- [Neuro-symbolic AI (Wikipedia)](https://en.wikipedia.org/wiki/Neuro-symbolic_AI) — 6유형 소개.
- [Neurosymbolic AI: The 3rd Wave (arXiv)](https://arxiv.org/abs/2012.05876) — 동기와 방향.
