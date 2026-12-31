# NIL 클러스터링

> 지식베이스(KB)에 없는 대상이라 NIL로 판정된 멘션들을 **같은 대상끼리 묶는** 작업. "이 세 멘션은 모두 같은 새 인물이다"라는 식으로, 각 묶음에 고유 ID를 준다. TAC KBP 개체 연결 평가에서 2011년부터 평가 대상이 됐다.

## 쉽게 말하면
도서관 목록에 없는 책을 가리키는 여러 쪽지가 쌓였다고 하자. 같은 책을 가리키는 쪽지끼리 묶어서 "미등록 도서 1번 묶음", "2번 묶음"으로 정리해 두면, 나중에 목록에 새 책이 등록될 때 한꺼번에 처리하기 쉽다.

## 자세히
(출처: 검색 결과로 확인한 TAC KBP 평가 개요 요약(2011, 2014, 2017) 열람 2026-12-31. 원 보고서를 직접 열어 본 것은 아니며 제목·요약 수준이다.)
- **정의**: KB에서 대상을 찾지 못한 시스템은 NIL을 돌려주고, **서로 다른 NIL 대상은 각각 다른 클러스터와 고유 ID를 부여**한다. 같은 대상을 가리키는 NIL 멘션끼리 묶는 것이 NIL 클러스터링이다.
- **TAC KBP에서**: NIL 예측은 2009년부터 TAC KBP에 포함됐고, NIL 클러스터링을 반영하도록 2011년 평가가 수정된 B-Cubed 지표(B-Cubed+)로 바뀌었다는 설명이 있다.
- **평가 지표**: 2014년 개요는 이전 KBP가 B-Cubed+를 썼고 그 해 처음 CEAF(Luo, 2005)를 적용했다고 한다. 2017년 개요는 클러스터링을 Mention CEAF로 평가하고, CEAFmC는 멘션 유형이 맞아야 하며 CEAFmC+는 KB 연결 대상도 맞아야 한다고 설명한다. CEAFm-1st는 문서당 첫 멘션만 채점해 문서 내 클러스터링 오류의 영향을 줄인다.
- **공참조 해결과의 관계**: NIL 클러스터링은 공참조 해결과 비슷해 같은 평가 지표(MUC, B³, CEAF)로 평가할 수 있다는 서술이 있다.
- **시스템 사례**: 2016년 USTC 시스템은 아주 단순한 규칙 기반 문자열 일치 클러스터링을, 2012년 UAlberta 시스템은 그래프 기반 계층 군집을 썼다.
- **데이터**: LDC의 2016~2017 EDL 패키지에 NIL 개체의 동치 클래스 클러스터가 정답으로 들어 있다.
- **왜 중요한가**: 새 개체가 많은 뉴스·SNS에서는 "새 대상이 몇 개이고 각각 어떤 멘션인가"를 알아야 KB 등록 후보를 만들 수 있다([신생 개체](#emerging-entity)). 낮은 신뢰도 멘션을 NIL로 보내는 설계와 함께 쓴다([신뢰도 임계값과 답변 보류](#confidence-threshold-abstain)).

## 그림으로 보기
```mermaid
flowchart LR
    M["NIL로 판정된 멘션들"] --> C["같은 대상끼리 군집"] --> I["클러스터마다 고유 ID"] --> R["KB 등록 후보"]
```

```mermaid
flowchart TD
    E["평가: B-Cubed+ → CEAF"] --> A["클러스터링 품질 측정"]
    A --> B["MUC · B³ · CEAF는 공참조에도 사용"]
```

## 예시
- 뉴스 100건에서 신인 그룹 "이름X"가 여러 번 나오되 KB에 없다면, 모든 "이름X" 멘션을 한 NIL 클러스터에 묶는다.
- 교육: 멘션 10개 카드를 주고 같은 대상끼리 묶어 보게 한 뒤, 정답 묶음과의 일치도를 직접 세어 본다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| NIL 클러스터링 | KB에 없는 멘션들을 같은 대상끼리 묶음 |
| NIL 예측 | KB에 없다고만 판단 |
| 공참조 해결 | 문서 안 표현이 같은 대상인지 묶기 |
| [신생 개체](#emerging-entity) | NIL 클러스터가 곧 새 개체 후보 |
| 일반 군집화 | 정답 클래스 없이 비슷한 것끼리 묶음 |

## 더 읽을거리
- [Overview of TAC-KBP2014 Entity Discovery and Linking Tasks](https://blender.cs.illinois.edu/paper/edl2014overview.pdf) — NIL 클러스터링 평가 변화.
- [Overview of TAC-KBP2017 13 Languages Entity Discovery and Linking](https://tac.nist.gov/publications/2017/additional.papers/TAC2017.KBP_Entity_Discovery_and_Linking_overview.proceedings.pdf) — CEAF 계열 지표.
