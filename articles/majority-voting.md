# 다수결 샘플링

> 다수결 샘플링(majority voting)은 같은 문제를 모델에게 **여러 번 풀게 해서 가장 많이 나온 최종 답을 채택**하는 방법이다. 추론 프롬프팅에서는 self-consistency, 평가에서는 maj@k라고 부른다.

## 쉽게 말하면
어려운 수학 문제를 혼자 한 번 풀면 실수할 수 있다. 같은 문제를 여러 번(40번) 풀게 하고, 풀이 과정은 제각각이어도 **결론이 가장 많이 겹친 답**을 고르면 우연한 실수는 걸러진다. 풀이 경로는 여러 갈래여도 정답은 하나로 모인다는 가정이다.

## 자세히
- **Self-Consistency**(Wang 등, 2022, arXiv 2203.11171, ICLR 2023): 사고의 사슬(CoT) 프롬프팅의 그리디 디코딩 대신 **여러 추론 경로를 샘플링**하고, 최종 답을 기준으로 가장 일관된(다수) 답을 고른다.
- **논문 초록의 개선폭**(CoT 대비): GSM8K +17.9%, SVAMP +11.0%, AQuA +12.2%, StrategyQA +6.4%, ARC-challenge +3.9%. 2차 출처에는 PaLM-540B가 GSM8K에서 56.5% → 74.4%(40 경로)라는 수치도 있다(미확인).
- **절차**: ① 예시가 담긴 CoT 프롬프트 ② 온도를 올려 N개 풀이 샘플링 ③ 각 풀이에서 최종 답만 추출 ④ 최빈값 선택. 풀이 문장은 비교하지 않고 **최종 답이 같은지**만 본다.
- **조건**: 답을 쉽게 비교할 수 있어야 한다(숫자·객관식). 자유 서술은 비교가 어려워 Universal Self-Consistency(arXiv 2311.17311)처럼 모델이 가장 일관된 답을 고르는 변형이 나왔다.
- **비용**: 호출이 N배로 늘어난다. 또 모델이 체계적으로 틀리는 문제에선 다수가 오답일 수 있다(일반 논의).
- **평가에서의 쓰임**: 한 번 채점은 우연에 흔들리므로 여러 샘플을 평균 내거나 다수결로 요약한다([평가 분산 보고](#eval-variance-reporting) 참고).

## 그림으로 보기
```mermaid
flowchart LR
  Q["문제"] --> S1["풀이 1 → 답 42"]
  Q --> S2["풀이 2 → 답 42"]
  Q --> S3["풀이 3 → 답 38"]
  Q --> S4["풀이 N → 답 42"]
  S1 --> V["답별 득표 집계"]
  S2 --> V
  S3 --> V
  S4 --> V
  V --> A["최빈 답 42 채택"]
```
```mermaid
flowchart TD
  G["그리디 디코딩<br/>풀이 1개"] -->|"샘플링 N개로 확장"| M["self-consistency"]
  M --> V["다수결"]
```

## 예시
```python
from collections import Counter
answers = [solve(q, temperature=0.7) for _ in range(20)]
final = Counter(answers).most_common(1)[0][0]
```
- 재무 계산 검증 봇에서 같은 문제를 5~10번 풀게 해 일치율이 낮으면 사람에게 넘기는 "불확실 표시"로도 쓴다(일치율을 신뢰도로 쓰는 것은 일반 관행).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 다수결 샘플링 | 최종 답의 최빈값을 고름 |
| [Best-of-N](#best-of-n) | 점수 모델이 가장 높게 매긴 하나를 고름 |
| [pass@k](#pass-at-k) | k번 중 한 번이라도 맞으면 성공 |
| [Chain-of-Thought](#chain-of-thought) | 단계별 풀이 유도. 다수결은 그 위에 얹는 앙상블 |

## 더 읽을거리
- [Self-Consistency Improves Chain of Thought Reasoning](https://arxiv.org/abs/2203.11171) — 원 논문(초록 확인).
- [Universal Self-Consistency](https://arxiv.org/pdf/2311.17311) — 자유 서술 답에 적용.
- [Self-Consistency Prompting: How Majority Voting Works](https://www.promptquorum.com/prompt-engineering/self-consistency-prompting) — 쉬운 해설.
