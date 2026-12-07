# 백지 상태 학습

> 사람의 지식·기보·손으로 만든 특징 없이, 규칙만 알고 처음부터(tabula rasa) 스스로 학습하는 방식. AlphaGo Zero가 대표 사례.

## 쉽게 말하면
바둑 규칙만 배운 아이가 책도 사범도 없이 자기 자신과만 수백만 판을 두며 실력을 키운다. 처음엔 엉망이지만 이긴 방식을 조금씩 강화하다 보면 어느새 사람이 몰랐던 수까지 둔다. 이것이 "백지에서 시작하는 학습"이다.

## 자세히
(DeepMind 블로그 「AlphaGo Zero: Starting from scratch」, Wikipedia, AlphaZero 논문 arXiv 1712.01815 기준)
- **이전 방식**: AlphaGo의 이전 버전은 수천 판의 사람 대국으로 학습했다. AlphaGo Zero는 무작위 플레이에서 출발해 자기 자신과의 대국만으로 배운다. 각 새 버전이 다음 버전의 더 강한 상대가 된다.
- **설계 단순화**: 입력은 흑·백 돌 위치뿐(손으로 설계한 특징 없음), 정책과 가치를 하나의 신경망으로 합치고([정책·가치 머리](#policy-value-heads)), 빠른 무작위 롤아웃 없이 신경망의 평가에 의존한다.
- **학습 속도**(Wikipedia): 3일 만에 AlphaGo Lee를 넘었고, 21일에 AlphaGo Master 수준, 40일에 이전 모든 버전을 능가했다. 처음 3일간 490만 번의 자기 대국. 블로그는 3일 후 Lee에 100:0, 약 40일 후 Master를 능가했다고 설명한다.
- **결과**: 위키 기준 AlphaGo Lee에 100전 100승, Master에 100전 89승. Elo 추정은 Zero(40일) 5,185, Master 4,858, Lee 3,739(블로그 그림에서는 Lee ≈ 3,700 또는 3,500로 표기가 엇갈려 수치는 참고용).
- **일반화**: AlphaZero는 같은 방식으로 체스·쇼기·바둑을 규칙만으로 약 24시간 학습해 각 분야 세계 챔피언 프로그램을 이겼다(논문 초록).
- **한계**(해석): 완벽한 시뮬레이터(게임 규칙)가 있고 승패가 명확해야 가능하다. 규칙이 불명확한 현실 업무에는 그대로 적용하기 어렵다. DeepMind도 단백질 접힘·에너지·재료 같은 구조적 문제로의 확장을 "아직 초기"라고 표현한다.

## 그림으로 보기
```mermaid
flowchart LR
    R["규칙만 아는 무작위 신경망"] --> G["자기 대국"] --> D["대국 데이터"] --> T["신경망 학습"] --> N["더 강한 신경망"] --> G
```

```mermaid
flowchart TB
    A["이전 AlphaGo<br/>사람 기보 + 특징 + 롤아웃"] --> B["AlphaGo Zero<br/>자기 대국 + 돌 위치 + 신경망 평가"]
```

## 예시
- 보드게임 AI를 만들 때 사람 데이터 없이 [자기 대국](#self-play)으로 시작하는 구조.
- 교육 사례: "정답 데이터를 모으기 어려운 문제에서 시뮬레이터로 데이터를 직접 만든다"는 발상으로 소개.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 백지 상태 학습 | 사람 데이터 없이 처음부터 |
| 모방 학습 | 사람 시연을 따라 배움 |
| 전이 학습 | 이미 학습한 모델을 재활용 |
| [자기 대국](#self-play) | 백지 학습의 데이터 생성 수단 |

## 더 읽을거리
- [AlphaGo Zero: Starting from scratch (DeepMind)](https://deepmind.google/discover/blog/alphago-zero-starting-from-scratch/) — 설계 변경과 의의
- [AlphaGo Zero (Wikipedia)](https://en.wikipedia.org/wiki/AlphaGo_Zero) — 학습 기간·전적·Elo
- [Mastering Chess and Shogi by Self-Play](https://arxiv.org/abs/1712.01815) — 일반화한 AlphaZero
