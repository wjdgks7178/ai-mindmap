# Ludii

> Maastricht 대학의 Digital Ludeme Project가 만든 일반 게임 시스템. 보드·카드·주사위·수학 게임을 "ludeme"이라는 단위 구성 요소로 기술해 하나의 플레이 가능한 데이터베이스에 담는다.

## 쉽게 말하면
레고 블록처럼, 게임을 "말이 움직이는 방식", "보드 모양", "승리 조건" 같은 작은 규칙 블록(ludeme)을 조립해 만듭니다. 전 세계 전통 게임을 같은 부품 체계로 기록하고, AI가 어떤 게임이든 두어 보게 할 수 있습니다.

## 자세히
(Ludii 포털과 위키백과)
- **개요**: 보드 게임·카드 게임·주사위 게임·수학 게임을 플레이, 평가, 설계할 수 있는 일반 게임 시스템.
- **ludeme 기반**: 게임을 게임 관련 정보의 단위인 ludeme들의 구조화된 집합으로 기술. 전통 전략 게임 가운데 가장 중요한 1,000개를 하나의 플레이 가능한 데이터베이스에 담는 것을 목표로 하고, 역사 정보와 플레이 가능한 버전을 제공합니다(현재 규모가 몇 개인지는 포털에서 확인하지 못했다).
- **도구**: 규칙 언어 레퍼런스와 튜토리얼, 플레이어 다운로드, AI 에이전트 개발용 API와 예제, 포럼, 대회(2022년 ICGA Computer Olympiad 내 GGP 대회).
- **프로젝트**: Digital Ludeme Project(ERC €2m Consolidator Grant 지원). 역사·고고학 자료에 현대 AI를 적용해 역사적 연구와 계산적 연구의 간극을 메우는 것이 목표이며, Maastricht University의 Department of Advanced Computing Sciences가 운영합니다.
- **활용**: 위키백과는 고대 로마 게임 *Ludus Coriovalli*의 규칙을 추정하는 데 Ludii가 쓰였다고 소개합니다.
- **계보**: [GDL](#game-description-language)의 한계(표현력·가독성)를 보완한 새 기술 언어의 하나(RBG와 함께, 2019~2020)로 평가됩니다([일반 게임 플레이](#general-game-playing)).

## 그림으로 보기
```mermaid
flowchart LR
    L["ludeme 블록: 보드·말·이동·종료"] --> G["게임 기술"] --> S["Ludii 시스템"]
    S --> P["플레이"]
    S --> E["AI 평가"]
    S --> D["새 게임 설계"]
```

```mermaid
flowchart TD
    A["고고학 자료·역사 기록"] --> B["규칙 후보 재구성"] --> C["Ludii에서 시뮬레이션"] --> D["가능성 평가"]
```

## 예시
- 연구자가 같은 AI 알고리즘을 수백 가지 전통 게임에서 비교 평가하는 실험 환경.
- 교육: "규칙을 데이터로 기술하면 AI가 새 게임에도 적응할 수 있다"는 예시.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| Ludii | ludeme 기반 게임 시스템·DB(2019~) |
| [GDL](#game-description-language) | 논리 기반 규칙 언어(2005~) |
| [AlphaZero](#alphazero) | 규칙이 주어진 특정 게임에 학습 |
| [MuZero](#muzero) | 규칙 없이 모델을 학습 |

## 더 읽을거리
- [Ludii (공식 포털)](https://ludii.games/) — 시스템·프로젝트 소개.
- [General game playing (Wikipedia)](https://en.wikipedia.org/wiki/General_game_playing) — Ludii의 위치와 활용.
