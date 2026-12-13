# RASCI와 지원 역할

> RASCI는 RACI에 **S(Support, 지원)** 를 더한 변형이다. 실행자(R)를 돕지만 결과를 책임지지는 사람을 따로 표시해, R이 너무 많아져 모호해지는 문제를 줄인다.

## 쉽게 말하면
이삿짐을 나를 때 "트럭 운전과 짐 배치 책임자(R)" 한 명이 있고, 짐을 같이 날라 주는 친구들(S)이 있다. 친구들은 돕지만 짐이 깨졌을 때 책임지는 사람은 아니다. 이 구분을 표에 적는 것이 RASCI다.

## 자세히
(Wikipedia "Responsibility assignment matrix"에서 변형 목록을 직접 읽었고, Support의 용도는 검색 결과 요약을 참고했다.)
- **정의(문서)**: "RASCI / RASIC / RASI"는 RACI에 **Support**를 더한 변형으로 나열된다. 이름 순서는 변형마다 다르다.
- **Support의 의미(검색 요약, 블로그 수준)**: R을 **실제 작업에서 돕는** 사람. 큰 여러 부서가 얽힌 프로젝트에서 전문가가 도와주지만 산출물의 주인은 아닐 때 쓴다는 설명이 있다.
- **C와의 차이**: C(Consulted)는 **의견을 구하는** 전문가이고 양방향 소통이다(문서). S는 **일을 함께 수행**하는 사람이다. 질문에 답만 하면 C, 손을 보태 작업하면 S로 나눈다(일반 원칙).
- **쓰는 법(일반 원칙)**: R이 한 업무에 4~5명씩 적혀 있으면 R은 핵심 실행자 1~2명으로 줄이고 나머지를 S로 내린다. 데이터 품질 프로그램처럼 부서가 많이 얽힌 업무에 쓸모 있다는 소개가 검색 결과에 있다(Gartner 언급은 주장 수준으로만 봤고 원문은 열지 못했다).
- **점검**: [RACI 공백·중복 점검](#raci-gap-check)의 규칙에 "S는 R이 있는 업무에만 있어야 한다"를 더할 수 있다(제안).
- **한계**: 역할이 늘면 표가 복잡해진다. 업무가 작다면 RACI로 충분하다.

## 그림으로 보기
```mermaid
flowchart TD
  R["R 실행 책임"] --- S["S 지원: 작업을 함께"]
  A["A 승인 책임"] --> R
  C["C 자문: 의견만"] --> R
  I["I 통보"]
  R --> I
```
```mermaid
flowchart LR
  X["R이 5명"] --> Y["누가 책임인지 모호"]
  Z["R 1명 + S 4명"] --> W["책임은 명확, 협업은 표시"]
```

## 예시
- 업무 "데이터 품질 규칙 구현": R=데이터 엔지니어, S=현업 분석가·QA, A=데이터 오너, C=법무, I=전 팀.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| R(Responsible) | 일을 끝낼 책임이 있는 실행자 |
| S(Support) | R을 돕는 사람 |
| C(Consulted) | 의견을 구하는 전문가(양방향) |
| [DACI](#daci-decision-model) | 결정 하나를 위한 별도 틀 |

## 더 읽을거리
- [Responsibility assignment matrix — Wikipedia](https://en.wikipedia.org/wiki/Responsibility_assignment_matrix) — RASCI 변형 목록(직접 읽음)
- [RACI vs RASCI — Lemon Learning](https://lemonlearning.com/blog/rasci-raci-what-are-the-key-differences) — 비교 글(검색 결과로 확인, 본문은 열지 않음)
