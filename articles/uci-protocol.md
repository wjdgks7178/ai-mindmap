# UCI 프로토콜

> Universal Chess Interface. 체스 엔진(생각하는 쪽)과 GUI·대회 프로그램(화면·진행 쪽)이 텍스트 명령으로 대화하는 표준.

## 쉽게 말하면
식당의 주방(엔진)과 홀(GUI)이 주문서 양식을 통일한 것과 같습니다. 어느 주방이든 같은 양식으로 주문을 받으니, 홀은 주방이 바뀌어도 그대로 쓸 수 있고, 주방은 홀이 어떻게 생겼는지 몰라도 됩니다.

## 자세히
- **탄생**: Rudolf Huber와 Stefan Meyer-Kahlen이 설계해 2000년 11월 공개(Chessprogramming wiki). 이전 표준인 WinBoard/XBoard(CECP)를 대체해 널리 쓰입니다.
- **역할 분담**: GUI가 게임 상태(모델)를 갖고, 무승부 선언(예: 3회 반복) 같은 판정을 하며, 오프닝 북·엔드게임 테이블에서 수를 고르기도 합니다. **엔진은 상태가 없는(stateless) 구조**로, 필요한 정보를 GUI가 매번 알려 줍니다. 생각 시작·정지는 GUI가 제어.
- **대화 방식**: 표준 입출력으로 한 줄짜리 텍스트 명령을 주고받는다. 대표 명령은 `uci`(인사), `isready`/`readyok`(준비 확인), `position`(국면 전달), `go`(생각 시작), `bestmove`(결과), `info`(탐색 정보). 이번에 읽은 페이지에는 명령 상세가 없어 명령 이름은 일반적으로 알려진 UCI 사양을 따른 것이며, 세부는 공식 사양서 확인이 필요하다.
- **장단점**: 옹호자는 상태가 없는 설계가 구현을 단순하게 하고 동기화 오류를 줄인다고 봅니다. 비판자는 핵심 결정을 GUI에 넘기고 시간 관리 정보가 부족하다고 지적합니다([시간 관리 휴리스틱](#time-management-heuristic)).
- **확장되는 발상**: 도구와 호스트 사이의 표준 규약이라는 점에서 LSP, [MCP](#mcp)와 같은 계열입니다.

## 그림으로 보기
```mermaid
sequenceDiagram
    participant G as GUI
    participant E as 엔진
    G->>E: uci
    E-->>G: uciok
    G->>E: isready
    E-->>G: readyok
    G->>E: position startpos moves e2e4
    G->>E: go wtime 60000 btime 60000
    E-->>G: info depth 20 score cp 25
    E-->>G: bestmove e7e5
```

```mermaid
flowchart LR
    A["엔진 A"] --- U["UCI"]
    B["엔진 B"] --- U
    U --- G1["GUI 1"]
    U --- G2["대회 서버"]
```

## 예시
- 서로 다른 GUI(Arena, Lichess 로컬 분석 등)에 같은 Stockfish 파일을 연결해 쓴다.
- 직접 해 보기: 터미널에서 엔진을 실행하고 `uci`, `isready`, `position startpos`, `go depth 10`을 입력해 보면 `bestmove`가 나온다.
- 교육: 모듈 사이의 "표준 인터페이스"가 왜 중요한지 설명하는 쉬운 사례.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| UCI | GUI가 제어, 엔진은 상태 없음 |
| XBoard/CECP | 엔진에 더 많은 권한. UCI 이전 표준 |
| [MCP](#mcp) | AI 모델과 도구의 연결 표준. 발상은 비슷(양쪽이 표준 규약으로 분리) |
| [Stockfish](#stockfish) | UCI로 말하는 엔진의 대표 |

## 더 읽을거리
- [UCI (Chessprogramming wiki)](https://www.chessprogramming.org/UCI) — 설계 철학, XBoard와의 차이, 논쟁.
