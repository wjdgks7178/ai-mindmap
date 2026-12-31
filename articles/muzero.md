# MuZero

> DeepMind의 강화학습 시스템. 게임 규칙을 미리 받지 않고도 "환경이 어떻게 변할지"를 스스로 학습한 모델 안에서 계획(탐색)해 바둑·체스·장기·Atari에서 높은 성능을 냈다.

## 쉽게 말하면
[AlphaZero](#alphazero)는 규칙서를 받은 선수입니다. MuZero는 규칙서 없이 직접 둬 보며 "이렇게 하면 이렇게 되더라"를 머릿속 시뮬레이터로 익히고, 그 머릿속 세계에서 수를 미리 훑어보는 선수입니다. 현실의 규칙은 몰라도 쓸 만한 상상 속 규칙을 만들어 내는 셈입니다.

## 자세히
- **발표**: 2019-11-19 프리프린트, 2020년 Nature 논문 "Mastering Atari, Go, chess and shogi by planning with a learned model".
- **세 함수**(별도의 신경망 부분): ① representation: 관측을 내부 상태(임베딩)로 바꿈 ② dynamics: 행동을 하면 내부 상태가 어떻게 변하고 보상이 얼마인지 예측 ③ prediction: 그 상태의 정책과 가치 예측. 탐색은 이 학습된 모델 안에서 일어납니다.
- **규칙 없이**: 게임 규칙·환경 역학을 입력으로 받지 않고, [자기대국](#self-play)과 상호작용으로 학습합니다. 오프닝 북이나 엔드게임 테이블은 쓰지 않았습니다.
- **성능**(위키백과 요약): 체스·장기는 약 100만 학습 스텝에서 AlphaZero와 비슷, 바둑은 50만 스텝에서 대등 후 100만 스텝에서 능가. Atari에서는 R2D2의 평균·중앙값을 넘었으나 일부 게임은 약했습니다.
- **후속**: EfficientZero(2021 말, Atari 100k에서 인간 평균의 194.3%), Stochastic MuZero(2022 초, 확률 요소 있는 게임), MuZero-RC(2022-02, YouTube VP9 비트레이트 제어, 품질 저하 없이 평균 4% 절감).
- **구현**: DeepMind는 의사코드만 공개했고, Werner Duvaud의 muzero-general 등 오픈소스 구현이 있습니다.
- **의미**: 월드 모델(세계 모델) 학습 + 계획의 대표 사례. 규칙을 정확히 쓸 수 없는 현실 문제로 가는 다리입니다.

## 그림으로 보기
```mermaid
flowchart LR
    O["관측"] --> R["representation: 내부 상태"]
    R --> P["prediction: 정책·가치"]
    R --> D["dynamics: 행동 → 다음 내부 상태·보상"]
    D --> P
    P --> S["내부 모델 안에서 탐색 → 행동"]
```

```mermaid
flowchart LR
    A["AlphaZero: 규칙 필요"] --> M["MuZero: 규칙을 학습한 모델"]
    M --> E["EfficientZero: 데이터 효율"]
    M --> S["Stochastic MuZero: 확률 게임"]
    M --> V["MuZero-RC: 영상 압축"]
```

## 예시
- Atari처럼 규칙이 코드에 숨겨진 환경에서, 시뮬레이터 없이 학습해 플레이.
- 응용: YouTube 영상 압축에서 "다음 프레임을 얼마나 압축할지" 결정을 계획 문제로 다룸.
- 교육: "AI가 내부 세계 모델을 만든다"는 개념의 쉬운 예([월드 모델](#world-model) 비교).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| MuZero | 규칙 없이 학습된 모델 안에서 계획 |
| [AlphaZero](#alphazero) | 규칙(시뮬레이터)을 알고 탐색 |
| [몬테카를로 트리 탐색](#monte-carlo-tree-search) | MuZero가 계획에 쓰는 계열의 탐색 방식 |
| [UCT 알고리즘](#uct-algorithm) | 탐색과 활용을 균형 맞추는 선택 규칙 |

## 더 읽을거리
- [MuZero (Wikipedia)](https://en.wikipedia.org/wiki/MuZero) — 세 함수·성능·후속 연구·구현.
