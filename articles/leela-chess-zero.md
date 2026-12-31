# Leela Chess Zero

> Google DeepMind의 AlphaZero를 본떠 만든 오픈소스 체스 엔진(Lc0). 자원봉사자들의 분산 자기대국으로 신경망을 키워 왔다.

## 쉽게 말하면
Stockfish가 "수를 아주 많이, 아주 빨리 계산하는 계산기"라면, Leela는 "수많은 대국을 직접 두며 감각을 키운 선수"에 가깝습니다. 처음엔 기물이 어떻게 움직이는지 규칙만 알았고, 자기 자신과 두면서 어떤 모양이 좋은지 스스로 배웠습니다. 그 연습 대국을 전 세계 자원봉사자들이 각자 컴퓨터로 나눠서 돌려 주었습니다.

## 자세히
- **출발**: 2018년 1월 9일 TalkChess.com에서 처음 알려졌고, Stockfish 개발자 Gary Linscott가 이끌었습니다(원저자는 Gian-Carlo Pascutto와 Linscott). 바둑 엔진 Leela Zero에서 파생됐고 [AlphaZero](#alphazero) 방식을 재현한 오픈소스입니다.
- **구조**: 신경망이 국면을 보고 두 가지를 냅니다. ① **정책**(다음 수 후보의 확률 분포) ② **평가값**(국면이 얼마나 유리한가). 정책은 탐색이 어느 수를 먼저 볼지 안내합니다([정책망](#policy-network), [가치망](#value-network)). 탐색은 AlphaZero 계열처럼 [몬테카를로 트리 탐색](#monte-carlo-tree-search) 형태로 알려져 있다(이번에 읽은 요약에는 용어가 명시돼 있지 않아 일반 설명을 따랐다).
- **훈련**: 규칙 외 지식 없이 시작해 자원봉사자들이 [자기대국](#self-play) 데이터를 만들고 강화학습으로 훈련했습니다. 위키백과에 따르면 2025년 6월 기준 누적 25억 판 이상이고 하루 약 100만 판입니다. 2024년 11월 기준 대부분의 모델은 예전 강화학습 실행의 데이터로 지도학습해 만듭니다.
- **네트워크 구조**: 초기에는 잔차 신경망([ResNet](#resnet)), 2022년부터 트랜스포머 기반으로 전환(Daniel Monroe·Philip Chalmers 설계). 체스판을 64개 토큰 시퀀스로 보고 [자기 주의](#self-attention)를 쓰며, 위치 정보 개선을 위한 smolgen을 둔다.
- **TCEC 성적**(위키백과): 시즌 13 Division 4 우승(2018-08), 시즌 14 Superfinal 50.5–49.5로 Stockfish에 석패, 시즌 15(2019-05) Superfinal에서 53.5–46.5로 승리, 시즌 17(2020) 52.5–47.5 승리. 시즌 19 이후엔 NNUE를 쓴 [Stockfish](#stockfish)에 계속 졌습니다([TCEC](#tcec)).
- **교훈**: 한때 신경망이 탐색을 이겼으나, [NNUE](#nnue)로 신경망을 CPU 탐색 엔진에 이식한 Stockfish가 다시 앞섰습니다. 두 접근이 서로 섞이며 발전한 사례.

## 그림으로 보기
```mermaid
flowchart LR
    P["현재 국면"] --> NN["신경망"]
    NN --> PO["정책: 수 후보 확률"]
    NN --> VA["평가값: 유불리"]
    PO --> S["트리 탐색"]
    VA --> S
    S --> B["최선의 수"]
```

```mermaid
flowchart LR
    V["자원봉사자 컴퓨터들"] --> G["자기대국 생성"]
    G --> D["서버: 학습 데이터"]
    D --> T["신경망 학습"]
    T --> N["새 네트워크 배포"]
    N --> V
```

## 예시
- Lc0는 무료로 내려받아 GUI(UCI 호환)에 연결해 쓸 수 있고, 분석 시 "수 후보의 확률"을 보여 줘 사람의 직관을 설명하기 좋습니다.
- 교육: "규칙만 주고 스스로 배우게 한 AI"의 구체 사례로 쓰고, 같은 국면에서 Stockfish와 Leela의 평가를 비교해 "탐색 대 학습"을 토론합니다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| Leela Chess Zero | 신경망 중심, GPU 선호, 오픈소스 AlphaZero 재현 |
| [AlphaZero](#alphazero) | DeepMind 비공개 원조 |
| [Stockfish](#stockfish) | 알파-베타 탐색 + NNUE, CPU |
| Leela Zero | 바둑용 원조 오픈소스 프로젝트 |

## 더 읽을거리
- [Leela Chess Zero (Wikipedia)](https://en.wikipedia.org/wiki/Leela_Chess_Zero) — 역사·훈련·TCEC 성적·트랜스포머 전환(마지막 일부는 못 읽음).
- [Top Chess Engine Championship (Wikipedia)](https://en.wikipedia.org/wiki/Top_Chess_Engine_Championship) — 대회 우승 기록.
