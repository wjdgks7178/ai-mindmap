# 범용 게임 플레이

> 게임 하나에 맞춘 프로그램이 아니라, 처음 보는 규칙만 받고도 여러 게임을 잘 두도록 설계한 AI 연구 분야(GGP, General Game Playing).

## 쉽게 말하면
체스만 파는 기사와 달리 "오늘 처음 하는 보드게임 규칙서를 읽고 바로 두는 사람"이다. 체스 엔진은 체스 전용이라 바둑에는 쓸 수 없지만, 범용 플레이어는 규칙서(규칙 기술)를 받아 즉석에서 전략을 만든다.

## 자세히
- **정의**: 둘 이상의 게임을 성공적으로 두는 AI를 설계하는 분야. 위키백과는 인공 일반 지능(AGI)으로 가는 필수적 이정표라고 소개한다. 주로 유한한 수, 동시 진행, 시작·중간·목표 상태가 있는 게임을 다룬다.
- **GDL(게임 기술 언어)**: Stanford Logic Group의 GGP 프로젝트가 규칙을 기술하는 언어. 호스트 서버가 수의 적법성을 검사하고 상태 변화를 알린다.
- **대회**: AAAI에서 2005~2016년 매년 열렸다. 적법한 수, 우위 확보, 빠른 종료를 평가한 뒤 더 복잡한 게임으로 결선을 치렀다.
- **방법**: 몬테카를로 트리 탐색([MCTS](#monte-carlo-tree-search))과 UCT가 대표적이다. CadiaPlayer(레이캬비크 대학)는 2007·2008·2012년 대회에서 우승했다.
- **다른 시스템**: Zillions of Games(1998, 첫 상업적 GGP 기술, 알파-베타·전치 테이블 사용), Ludii(2020, Digital Ludeme Project, "ludeme" 단위로 더 읽기 쉬운 규칙 기술).
- **현대 AI와의 연결**: [AlphaZero](#alphazero)는 MCTS를 쓰는 범용 방식으로 체스·장기·바둑에서 전용 알고리즘과 맞먹거나 넘었다. MuZero(arXiv 1911.08265)는 규칙을 모르고도 환경의 보상·정책·가치를 예측하는 모델을 학습해 Go·체스·쇼기에서 AlphaZero와 맞먹고 Atari 57게임에서 최고 성능을 냈다(논문 초록).
- **한계**: AlphaZero·MuZero는 게임마다 새로 학습해야 한다. 규칙만 보고 즉시 두는 능력과는 다르다.

## 그림으로 보기
```mermaid
flowchart LR
    R["규칙 기술 GDL"] --> P["범용 플레이어"] --> S["탐색 MCTS"] --> M["수 선택"]
```

```mermaid
flowchart LR
    Z["Zillions 1998"] --> G["Stanford GGP 대회 2005"] --> A["AlphaZero 2017"] --> MU["MuZero 규칙 없이 학습"] --> L["Ludii 2020"]
```

## 예시
- 새로 만든 보드게임의 규칙을 GDL이나 Ludii로 기술하면 AI가 즉시 상대 역할을 한다. 게임 디자이너가 규칙의 균형을 점검하는 데 쓴다.
- 교육: 체스 엔진과 범용 플레이어를 비교해 "전문가 대 범용"을 AI의 일반화 문제로 토론한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 범용 게임 플레이 | 규칙이 주어진 여러 게임을 두는 분야 |
| [Stockfish](#stockfish) | 체스 전용 엔진 |
| [AlphaZero](#alphazero) | 규칙을 알고 게임별로 학습 |
| MuZero | 규칙도 모르고 모델을 학습 |
| [전이 학습](#transfer-learning) | 한 과제 학습을 다른 과제에 옮김 |

## 더 읽을거리
- [General game playing (Wikipedia)](https://en.wikipedia.org/wiki/General_game_playing) — GDL·대회·Ludii·MuZero 연결(끝부분 일부 미확인).
- [MuZero (arXiv 1911.08265)](https://arxiv.org/abs/1911.08265) — 규칙 없이 계획하는 학습 모델(초록).
