# 마르코프 연쇄 추천

> 다음 행동이 **직전 몇 개 행동에만** 의존한다고 가정하고 아이템 간 전이 확률로 다음 아이템을 예측하는 순차 추천의 고전 방식.

## 쉽게 말하면
"라면을 산 사람은 다음에 계란을 산다"처럼 직전 구매에서 다음 구매로 넘어가는 확률 표를 만든다. 그 사람의 긴 과거는 거의 보지 않는다.

## 자세히
- **정의**: 1차 마르코프 연쇄는 P(다음 | 직전 1개). n차는 직전 n개를 본다.
- **강점**: 단순하고 학습이 빠르며 **희소 데이터**에서 잘 작동한다(SASRec 논문 초록의 설명: MC는 희소 데이터에서 단순 모델이 낫다).
- **약점**: 장기 패턴을 못 본다. RNN은 이를 잡지만 복잡하다 → [GRU4Rec](#gru4rec).
- **계보(해석)**: 마르코프 연쇄 → RNN → 셀프 어텐션([SASRec](#sasrec)). SASRec는 MC처럼 소수의 관련 행동에 집중하면서 장기 패턴도 본다.
- **구현 감각**: 전이 행렬은 아이템 수 N일 때 N×N으로 희소 저장한다. 데이터가 적은 쌍은 스무딩이 필요(해석).

## 그림으로 보기
```mermaid
flowchart LR
    A["라면"] -->|"0.4"| B["계란"]
    A -->|"0.2"| C["파"]
    B -->|"0.3"| D["우유"]
```
```mermaid
flowchart TD
    M["마르코프"] --> R["RNN"] --> T["셀프 어텐션"]
```

## 예시
```python
from collections import Counter, defaultdict
trans = defaultdict(Counter)
for seq in sessions:
    for a, b in zip(seq, seq[1:]):
        trans[a][b] += 1
next_item = trans["라면"].most_common(3)
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 마르코프 | 직전 n개만, 단순·희소 강함 |
| [GRU4Rec](#gru4rec) | 세션 전체를 상태로 압축 |
| [SASRec](#sasrec) | 어텐션으로 관련 과거 선택 |

## 더 읽을거리
- [Self-Attentive Sequential Recommendation (arXiv 1808.09781)](https://arxiv.org/abs/1808.09781) — MC·RNN 비교 배경.
