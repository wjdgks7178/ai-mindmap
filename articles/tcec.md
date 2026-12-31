# TCEC

> Top Chess Engine Championship. 체스 엔진끼리 같은 하드웨어에서 겨루는 온라인 챔피언십으로, 엔진 실력의 사실상 "월드컵"이다.

## 쉽게 말하면
사람의 체스에 세계선수권이 있듯, 프로그램에도 있습니다. 모든 엔진이 똑같은 고성능 컴퓨터에서 같은 조건으로 두고, 생중계됩니다. 엔진 개발자들은 여기서의 순위로 자기 엔진을 평가하고, 시청자들은 AI의 수를 구경합니다.

## 자세히
- **역사**(위키백과): 2010년 시작(원래 Thoresen Chess Engines Competition). 2012년 잠시 중단됐다가 2013년 초 nTCEC라는 이름으로 재개.
- **형식**: 시즌은 여러 대회로 이루어집니다. 11번째 시즌부터 디비전(리그) 방식, 13번째 시즌부터 상위 32개 엔진의 5라운드 단판 컵이 있다. 21번째 시즌 전까지는 예선과 "superfinal"로 구성되어, 우승자가 TCEC Grand Champion이 됐다. 이후 스위스 토너먼트·Fischer Random 대회 등으로 넓어졌다.
- **조건**: 모든 엔진이 같은 고사양 하드웨어(Linux)에서 경기, pondering 꺼짐, 7-men [Syzygy 엔드게임 테이블](#syzygy-tablebase) 사용 가능. 오프닝은 주최 측이 단계마다 정한 [오프닝 북](#opening-book)으로 시작합니다.
- **우승 기록(위키백과)**: 시즌 1–2 Houdini 1.5a, 4 Houdini 3, 5·7·8 Komodo, 15·17 Leela Chess Zero, 그 외 6·9·11–14·16·18–29 [Stockfish](#stockfish). 시즌 10의 Houdini 6.03은 이후 실격 처리로 무효. Stockfish는 시즌 29 기준 누적 19회 우승.
- **의미**: Fishtest로 다듬어진 Stockfish, 신경망 방식 [Leela](#leela-chess-zero) 등 서로 다른 접근이 같은 조건에서 비교되는 장이다. AI 벤치마크의 "통제된 조건에서 비교" 사례로 볼 수 있다.

## 그림으로 보기
```mermaid
flowchart LR
    D4["Division 4"] --> D3["Division 3"] --> D2["Division 2"] --> D1["Premier Division"] --> SF["Superfinal"] --> GC["Grand Champion"]
```

```mermaid
flowchart LR
    H["Houdini 시기"] --> K["Komodo"] --> S["Stockfish 우세"]
    S --> L["Leela 우승 2회"]
    L --> S2["NNUE Stockfish 재우세"]
```

## 예시
- 새 엔진 버전을 만든 개발자가 TCEC 하위 디비전에서 승격해 가며 실력을 증명한다.
- 교육: AI 평가에서 "같은 하드웨어·같은 시간·같은 오프닝"을 맞추는 이유를 보여 주는 소재([벤치마크 공정성](#benchmark-fairness-checklist)).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| TCEC | 엔진 대 엔진 공개 챔피언십 |
| [Fishtest](#fishtest) | 엔진 내부 변경을 검증하는 비공개 테스트 인프라(자원봉사 CPU) |
| 사람 체스 월드챔피언십 | 사람끼리. 엔진 순위와는 별개 |
| [UCI 프로토콜](#uci-protocol) | 대회에서 엔진과 진행 프로그램이 대화하는 표준 |

## 더 읽을거리
- [Top Chess Engine Championship (Wikipedia)](https://en.wikipedia.org/wiki/Top_Chess_Engine_Championship) — 형식·우승 기록.
- [Leela Chess Zero (Wikipedia)](https://en.wikipedia.org/wiki/Leela_Chess_Zero) — TCEC에서의 Leela 성적.
