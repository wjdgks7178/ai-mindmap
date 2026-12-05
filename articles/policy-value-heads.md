# 정책·가치 머리

> 하나의 신경망이 두 가지를 동시에 내놓는 구조: 어떤 수를 둘지(정책)와 지금 판세에서 누가 이길지(가치). AlphaGo Zero가 둘을 한 망으로 합쳤다.

## 쉽게 말하면
바둑 코치가 한 번의 눈길로 "다음 후보 수는 이거고, 지금은 흑이 좀 유리하다"를 동시에 말해 주는 것이다. 예전엔 두 명의 코치(수 선택 코치, 승률 평가 코치)가 따로 있었다.

## 자세히
(DeepMind 블로그 「AlphaGo Zero: Starting from scratch」, Wikipedia 기준)
- **이전 AlphaGo**: 수를 고르는 정책망과 승자를 예측하는 가치망을 따로 썼고, 수천 판의 사람 대국으로 학습했다. 입력에는 소수의 손으로 설계한 특징을 더했고, 빠른 무작위 대국(롤아웃)으로 승률을 추정했다.
- **AlphaGo Zero**: 정책과 가치를 하나의 네트워크로 합쳐 학습·평가를 효율화했다. 입력은 흑백 돌의 위치뿐이고, 롤아웃 없이 신경망의 국면 평가에 의존한다.
- **구조**: 20 또는 40개 잔차 블록, 256채널의 [ResNet](#resnet)에 정책 머리와 가치 머리가 달려 있다(Wikipedia).
- **학습 순환(블로그)**: ① 바둑에 대해 아무것도 모르는 상태에서 시작 → ② 탐색과 함께 자기 대국 → ③ 다음 수와 최종 승자를 예측하도록 망 갱신 → ④ 갱신된 망을 다시 탐색과 결합해 더 강한 버전 → 반복. 3일 자기 대국 후 이전 AlphaGo를 100–0, 40일 후 AlphaGo "Master"를 넘어섰다. 탐색 방식의 세부는 블로그가 상세히 다루지 않는다.
- 다중 머리(multi-head) 구조는 한 몸통(공유 표현)에 여러 출력을 다는 일반적 설계 패턴이다(일반 설명). 큰 틀은 [자기 대국](#self-play), 탐색은 [몬테카를로 트리 탐색](#monte-carlo-tree-search).

## 그림으로 보기
```mermaid
flowchart LR
    B["바둑판 입력"] --> N["공유 신경망 몸통<br/>잔차 블록"] --> P["정책 머리: 수 확률"]
    N --> V["가치 머리: 승률"]
```

```mermaid
flowchart LR
    A["AlphaGo<br/>정책망 + 가치망 + 롤아웃"] --> Z["AlphaGo Zero<br/>하나의 망, 롤아웃 없음"]
```

## 예시
- 일반 설계: 하나의 인코더로 "분류"와 "점수 예측"을 동시에 하는 다중 과제 모델도 같은 패턴.
- 교육: 코치 두 명을 한 명으로 합치면 무엇이 효율적인가를 토론.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 정책 | 어떤 행동을 할지의 확률 분포 |
| 가치 | 현재 상태에서의 기대 결과(승률) |
| [롤아웃](#rollout-simulation) | 끝까지 모의로 두어 평가(AlphaGo Zero는 쓰지 않음) |

## 더 읽을거리
- [AlphaGo Zero: Starting from scratch (DeepMind)](https://deepmind.google/discover/blog/alphago-zero-starting-from-scratch/) — 이전 버전과의 차이와 학습 순환.
- [AlphaGo Zero (Wikipedia)](https://en.wikipedia.org/wiki/AlphaGo_Zero) — 구조와 자원.
