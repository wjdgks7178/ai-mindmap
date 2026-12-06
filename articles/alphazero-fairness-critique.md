# AlphaZero 비교 조건 비판

> 2017년 12월 AlphaZero가 Stockfish 8을 이긴 100판 대결에 대해 "조건이 공정하지 않았다"고 제기된 비판들과, 2018년 Science 논문에서 DeepMind가 조건을 바꿔 다시 낸 결과를 정리한 노드.

## 쉽게 말하면
달리기 대회에서 한 선수는 자기 전문 종목(1분 단거리)으로 정해 놓고 다른 선수는 평소 운동화가 아닌 신발을 신겼다는 논란과 같다. 이긴 사실은 다툼이 없지만, 얼마나 큰 차이로 이겼는지는 조건에 따라 달라진다.

## 자세히
- **2017년 프리프린트 조건**: 수당 1분, AlphaZero는 TPU 4개, Stockfish 8은 64스레드와 1GB 해시. 100판에서 AlphaZero 28승 0패 72무(백 25승, 흑 3승)(Wikipedia).
- **시간 관리 비판**: Stockfish 개발자 Tord Romstad는 수당 고정 1분이어서 Stockfish의 시간 관리 휴리스틱을 못 쓰고 이는 강도를 크게 떨어뜨린다고 말했다.
- **설정 비판**: Romstad는 쓴 Stockfish가 1년 된 버전이고, 시험한 것보다 훨씬 많은 스레드로 돌렸으며 그 스레드 수에 비해 해시 테이블이 작았다고 지적했다. 해시 크기는 자료마다 숫자가 다르고(1GB 대 32MB), 위키 토론의 한 댓글은 약해진 정도가 약 10 Elo 수준이라고 추정했다(개인 의견).
- **오프닝북·하드웨어 비판**: Nakamura와 Kaufman은 Stockfish가 최적화된 오프닝 DB를 쓰면 더 접전이었을 것이라 했고, Nakamura는 Stockfish가 사실상 노트북 급이었다고 했다. 반대로 논문은 각 엔진이 설계된 하드웨어에서 돌았다고 답한다.
- **2018 Science 논문(재대결)**: DeepMind는 AlphaZero가 슈퍼컴퓨터에서 대국한 게 아니라(학습에는 TPU 5,000개) 대국은 TPU 4개와 44코어 CPU로 했다고 밝혔다. TCEC 슈퍼파이널 조건(44코어, Syzygy 엔드게임 테이블, 해시 32GB, 3시간+수당 15초)으로 1,000판에서 155승 6패 839무. Stockfish는 10대1 시간 우위를 줘야 맞섰다(Wikipedia 서술). 상대는 "Stockfish 9 dev"였다.
- **시간 제한 실험**: 검색된 요약에 따르면 AlphaZero는 시간을 10분의 1만 줘도 이겼고 30분의 1에서 Stockfish가 이겼다.
- **정리**: 하드웨어 종류가 달라 "같은 조건"을 정의하기 어렵다. 논란 이후에도 승리 자체는 유지됐다는 서술이 많지만, 비판 측은 여전히 TCEC 외 조건의 공정성을 따진다. 이 노드에서 ChessBase 등 원문 기사는 열어 보지 못했다.

## 그림으로 보기
```mermaid
flowchart LR
    A["2017 프리프린트: 수당 1분"] --> B["비판: 시간 관리 · 해시 · 오프닝북 · 버전"]
    B --> C["2018 Science: TCEC 조건 1000판"]
    C --> D["155승 6패 839무"]
```

```mermaid
flowchart TB
    F["공정한 비교 조건?"] --> H["하드웨어 종류"]
    F --> T["시간 제한 방식"]
    F --> S["엔진 설정 · 버전"]
    F --> O["오프닝북"]
```

## 예시
- 신제품 벤치마크 보고서를 읽을 때 "경쟁 제품이 최적 설정이었나"를 확인하는 습관의 사례.
- 교육: AI 성능 비교 기사에서 조건(하드웨어·시간·설정)을 찾아 표로 정리하는 활동.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 비교 조건 비판 | 대결 방식의 공정성 논란 |
| [AlphaZero](#alphazero) | 비교 대상 시스템 자체 |
| [Stockfish](#stockfish) | 상대 엔진, 이후 NNUE로 진화 |
| [범용 게임 플레이](#general-game-playing) | 규칙만 주고 학습한다는 AlphaZero의 의의 |

## 더 읽을거리
- [AlphaZero (Wikipedia)](https://en.wikipedia.org/wiki/AlphaZero) — 2017 대결 조건, 비판, 2018 재대결(끝부분 일부 미확인).
- [AlphaZero: Comparing orang-utans and apples (ChessBase)](https://en.chessbase.com/post/alpha-zero-comparing-orang-utans-and-apples) — 시간 관리 비판(검색 결과로만 확인).
