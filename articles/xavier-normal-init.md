# Xavier 초기화

> Xavier(=Glorot) 초기화는 층을 지날 때 신호와 기울기의 분산이 너무 커지거나 작아지지 않도록, 가중치를 층의 입력·출력 크기에 맞춘 분산으로 뽑는 초기화 방법이다. 정규분포 버전이 Xavier normal이다.

## 쉽게 말하면
마이크 소리를 여러 증폭기에 연달아 통과시킨다고 하자. 증폭이 조금만 크거나 작아도 몇 단 뒤에는 소리가 찢어지거나 사라진다. Xavier는 "각 단의 증폭도를 단 수와 폭에 맞춰 딱 중간으로" 정하는 규칙이다.

## 자세히
- **출처**: Glorot & Bengio(AISTATS 2010). 깊은 순전파 신경망이 무작위 초기화 + 경사하강으로 잘 학습되지 않는 이유를 활성값·기울기가 층마다 어떻게 변하는지로 분석하고, 더 빠른 수렴을 주는 새 초기화를 제안했다(초록 확인).
- **PyTorch 공식 정의(문서 확인)**
  - `xavier_normal_`: N(0, std²), std = gain × √(2 / (fan_in + fan_out))
  - `xavier_uniform_`: U(−a, a), a = gain × √(6 / (fan_in + fan_out))
  - 기본 gain=1.0, `calculate_gain("relu")`는 √2.
- **fan_in / fan_out**: 층의 입력 노드 수와 출력 노드 수. 둘의 평균으로 분산을 잡아 순전파·역전파 양쪽을 절충한다.
- **임베딩에서**: 임베딩 표는 (아이템 수 × 차원) 행렬이다. fan_in·fan_out이 사실상 아이템 수와 차원이라, Xavier를 그대로 쓰면 아이템이 수백만일 때 값이 매우 작아진다. 그래서 임베딩은 N(0, 0.01²)처럼 작은 고정 표준편차를 쓰는 경우도 많다([임베딩 초기 크기](#embedding-init-scale)). 어느 쪽이 나은지는 모델·데이터마다 달라 실험으로 정한다.
- **활성화 함수**: Xavier는 tanh·sigmoid 계열을 염두에 둔 분석이다. ReLU 계열에는 He 초기화(분산 2/fan_in)를 쓰는 것이 일반적이다.

## 그림으로 보기
```mermaid
flowchart LR
  I["입력 신호<br/>분산 1"] --> L1["층 1"] --> L2["층 2"] --> L3["층 3"]
  L3 --> O["출력"]
  W["가중치 분산을<br/>2/(fan_in+fan_out)로"] -.-> L1
  W -.-> L2
  W -.-> L3
```
```mermaid
flowchart TD
  A["분산이 너무 큼"] --> B["포화·폭발"]
  C["분산이 너무 작음"] --> D["신호 소멸"]
  E["Xavier 규칙"] --> F["층마다 분산 유지"]
```

## 예시
```python
import torch.nn as nn
lin = nn.Linear(256, 128)
nn.init.xavier_normal_(lin.weight)          # std = sqrt(2/(256+128))
emb = nn.Embedding(1_000_000, 64)
nn.init.normal_(emb.weight, mean=0, std=0.01)  # 임베딩은 작은 고정 std를 흔히 사용
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| Xavier normal | N(0, 2/(fan_in+fan_out)) |
| Xavier uniform | 같은 분산을 균등분포로 |
| He 초기화 | ReLU용, 분산 2/fan_in |
| 임베딩 N(0,0.01²) | 아이템 수에 무관한 고정 크기 |

## 더 읽을거리
- [Glorot & Bengio 2010 (PMLR)](https://proceedings.mlr.press/v9/glorot10a.html) — 초록 확인.
- [PyTorch nn.init 문서](https://docs.pytorch.org/docs/2.16/nn.init.html) — xavier 공식 직접 확인.
