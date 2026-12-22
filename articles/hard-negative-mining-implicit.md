# 어려운 음성 채굴

> 모델이 지금 **높은 점수를 매기는 미관측 아이템**(헷갈리는 음성)을 골라 음성으로 쓰는 학습 방법. 학습 신호가 강하지만 거짓 음성 위험도 크다.

## 쉽게 말하면
시험공부에서 이미 아는 쉬운 문제만 풀면 실력이 늘지 않는다. 자꾸 틀리는 헷갈리는 문제를 골라 푸는 게 효과적이다. 단, 그 "헷갈리는 문제"의 정답지가 틀렸을 수도 있다.

## 자세히
(WWW'23 "On the Theories Behind Hard Negative Sampling for Recommendation" 요약 기준)
- **동기**: 균등 표집한 음성은 대부분 쉬워 기울기에 기여가 작고 수렴이 느리다.
- **어려운 음성**: 모델이 높은 점수를 주는 미관측 아이템. 결정 경계를 다듬는 데 유익하다.
- **위험**: 어려운 음성은 미래 테스트에서 실제 긍정일 가능성이 높다 → [거짓 음성](#false-negatives-recsys).
- **절충**: "준-어려운(semi-hard)" 음성. NegSampleLab(비피어리뷰 소규모 실험)은 semi-hard가 균등 대비 Recall@10을 약 6.2% 높였고, 가장 어려운 음성만 쓰면 오히려 균등보다 크게 낮았다고 보고한다(참고용).
- **실무 팁(해석)**: 어려운 음성 비중을 점진적으로 높이는 커리큘럼, 균등+어려운 혼합.

## 그림으로 보기
```mermaid
flowchart LR
    M["현재 모델 점수"] --> R["미관측 아이템 순위"] --> H["상위(점수 높음) = 어려운 음성"]
    H --> L["강한 학습 신호"]
    H --> F["거짓 음성 위험"]
```
```mermaid
flowchart TD
    A["쉬운 음성"] --> A1["신호 약함"]
    B["준-어려운"] --> B1["균형"]
    C["가장 어려운"] --> C1["거짓 음성 위험 큼"]
```

## 예시
```python
cand = np.random.choice(unobserved, 100)
scores = model.score(u, cand)
hard = cand[np.argsort(-scores)[:5]]   # 점수 높은 5개를 음성으로
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 쉬운(균등) 음성 | 안전하나 신호 약함 |
| 어려운 음성 | 신호 강하나 거짓 음성 위험 |
| [인기도 기반 표집](#uniform-vs-popularity-sampling) | 인기 아이템을 음성으로 뽑음 |

## 더 읽을거리
- [On the Theories Behind Hard Negative Sampling for Recommendation (arXiv 2302.03472)](https://arxiv.org/pdf/2302.03472) — 이론적 근거.
- [NegSampleLab](https://github.com/bagheri365/NegSampleLab) — 소규모 비교 실험(비피어리뷰).
