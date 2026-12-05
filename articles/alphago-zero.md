# AlphaGo Zero

> 2017년 10월 DeepMind가 공개한, 사람 대국 데이터 없이 무작위 플레이에서 시작해 자기 대국만으로 바둑을 배운 AlphaGo의 후속 버전.

## 쉽게 말하면
규칙만 아는 초보가 자기 자신과 수백만 판을 두면서 인류가 쌓은 바둑 지식을 따라잡고 넘어선 이야기다. 사람의 기보가 꼭 필요하지 않을 수 있다는 점을 보였다.

## 자세히
(DeepMind 블로그와 Wikipedia 기준)
- **이전 버전과 차이**: 사람 대국 수천 판 대신 무작위 플레이에서 시작, 입력은 흑백 돌 위치뿐(이전엔 손설계 특징), 정책망·가치망을 하나로 합침, 롤아웃 없음([정책·가치 머리](#policy-value-heads), [롤아웃](#rollout-simulation)).
- **성과**: 3일 학습 후 AlphaGo Lee를 100–0, 21일 만에 AlphaGo Master 수준, 40일 만에 이전 모든 버전 초월. 첫 3일간 자기 대국 490만 판.
- **구조·자원**: 20 또는 40개 잔차 블록·256채널의 [ResNet](#resnet), GPU 워커 64개와 CPU 파라미터 서버 19개로 학습, 추론은 TPU 4개. 한 시스템이 2017년 하드웨어 기준 약 2,500만 달러로 인용됐고 Epoch.ai는 학습 연산을 3e23 FLOPs로 추정.
- **후속**: 2017년 12월 AlphaZero가 바둑·체스·쇼기로 일반화되어 3일 학습한 AlphaGo Zero를 60–40으로 이겼다([AlphaZero](#alphazero)).
- **의미**: [자기 대국](#self-play)이 사람 데이터 의존을 줄일 수 있음을 보였다. 다만 규칙과 승패가 명확한 영역에서의 결과다.
- 주의: Nature 논문 본문은 접근하지 못해 블로그와 Wikipedia에 의존했다.

## 그림으로 보기
```mermaid
flowchart LR
    R["무작위 플레이"] --> S["탐색 + 자기 대국"] --> U["망 갱신"] --> S
    U --> T["3일: AlphaGo Lee 격파 100–0"]
```

```mermaid
flowchart LR
    A["AlphaGo Lee 2016"] --> M["AlphaGo Master 2017"] --> Z["AlphaGo Zero 2017.10"] --> AZ["AlphaZero 2017.12"]
```

## 예시
- 교육: "사람 데이터 없이 배운다"는 말의 의미와 한계(규칙·승패 신호가 필요)를 토론.
- 비교: 사람 기보로 시작한 AlphaGo와 비교해 학습 속도·창의성 차이를 정리.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| AlphaGo Zero | 바둑, 사람 데이터 없음 |
| [AlphaGo](#alphago-2016) | 사람 기보 + 강화학습 |
| [AlphaZero](#alphazero) | 바둑·체스·쇼기 일반화 |

## 더 읽을거리
- [AlphaGo Zero: Starting from scratch (DeepMind)](https://deepmind.google/discover/blog/alphago-zero-starting-from-scratch/) — 차이와 학습 순환.
- [AlphaGo Zero (Wikipedia)](https://en.wikipedia.org/wiki/AlphaGo_Zero) — 성과·자원.
