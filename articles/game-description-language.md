# 게임 기술 언어 GDL

> Game Description Language. 게임의 규칙을 논리식으로 적어, 프로그램이 규칙만 읽고 처음 보는 게임도 둘 수 있게 한 언어. Stanford 일반 게임 플레이(GGP) 프로젝트의 표준.

## 쉽게 말하면
보드게임 설명서를 컴퓨터가 읽을 수 있는 정확한 문법으로 쓴 것입니다. "누가 참가하고, 처음 판은 어떻고, 어떤 수가 가능하고, 수를 두면 판이 어떻게 바뀌고, 언제 끝나고, 점수는 어떻게 되는지"를 규칙 목록으로 적습니다.

## 자세히
(위키백과)
- **제안**: Michael Genesereth가 Stanford GGP 프로젝트의 일부로 설계한 논리 프로그래밍 언어. Datalog의 변형이며 보통 접두 표기에 변수는 `?`로 표시합니다.
- **기술 항목**: 플레이어(`role`), 초기 상태(`init`), 합법 수(`legal`), 상태 갱신(`next`), 종료 조건(`terminal`), 목표 값(`goal`)과 보조 키워드 `true`, `does`, `distinct`.
- **예시**: 위키백과는 틱택토 규칙(두 플레이어, 빈 판, 합법적인 표시 수, 승리·무승부 조건)으로 설명합니다.
- **확장**: GDL-II는 `sees`와 `random`을 더해 우연·숨겨진 정보(카드 게임)를 다루고, Michael Thielscher의 GDL-III는 규칙이 플레이어가 아는 것에 따라 달라지는 인식론적 게임을 기술합니다.
- **GGP에서의 역할**: 게임 서버가 GDL 규칙으로 수의 합법성을 검증하고 상태를 알려 주며, 플레이어 프로그램은 규칙만 받아 즉석에서 전략을 만듭니다. 우승 프로그램(CadiaPlayer 2007·2008·2012, Ary 2009·2010 등)은 [몬테카를로 트리 탐색](#monte-carlo-tree-search)(UCT)을 널리 사용했습니다([일반 게임 플레이](#general-game-playing)).
- **한계와 후속**: 표현력과 가독성의 한계를 보완하려고 Regular Boardgames(RBG)와 [Ludii](#ludii)가 나왔습니다.

## 그림으로 보기
```mermaid
flowchart LR
    R["GDL 규칙: role·init·legal·next·terminal·goal"] --> S["게임 서버"]
    S --> P["플레이어 프로그램: 규칙만 보고 전략 생성"]
    P --> M["수 제출"] --> S
```

```mermaid
flowchart TD
    G["GDL"] --> G2["GDL-II: 우연·숨은 정보"]
    G2 --> G3["GDL-III: 인식론적 규칙"]
```

## 예시
- 틱택토: `role(x)`, `role(o)`, `init(cell(1,1,b))` 같은 사실로 초기 판을 쓰고, `legal(P, mark(X,Y)) :- true(cell(X,Y,b))` 식으로 빈칸만 둘 수 있게 정의(표기는 개략적 예시).
- 교육: 규칙을 형식화하는 연습이 "법·정책을 기계가 읽는 규칙으로 바꾸기"와 닮았음을 보여 줌.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| GDL | 논리 프로그래밍 기반 게임 규칙 언어 |
| [Ludii](#ludii) | ludeme 기반, 사람이 읽기 쉬운 기술 |
| [MuZero](#muzero) | 규칙을 받지 않고 학습으로 모델을 만듦 |
| 게임 엔진 코드 | 특정 게임 구현. GDL은 일반 게임용 표준 규칙 표현 |

## 더 읽을거리
- [Game Description Language (Wikipedia)](https://en.wikipedia.org/wiki/Game_Description_Language) — 키워드·예시·확장.
- [General game playing (Wikipedia)](https://en.wikipedia.org/wiki/General_game_playing) — GGP 대회와 우승 프로그램.
