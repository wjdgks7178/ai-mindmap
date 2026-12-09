# PROV-O

> W3C PROV 데이터 모델을 OWL2 온톨로지(RDF)로 옮긴 표준. 출처 정보를 컴퓨터가 교환·질의할 수 있는 그래프(트리플) 형식으로 쓰게 해 준다.

## 쉽게 말하면
PROV가 "출처를 이렇게 생각하자"는 개념이라면, PROV-O는 그 개념을 컴퓨터가 읽는 공통 말(어휘 사전)로 적어 둔 것이다. 서로 다른 시스템이 같은 단어(`prov:wasGeneratedBy` 등)로 출처를 적으면 합치고 검색할 수 있다.

## 자세히
W3C PROV-O 권고안(2013-04-30, 2026-12 열람; 문서의 처음 부분만 읽었다)에서 확인한 내용이다.
- **정체**: PROV 데이터 모델을 OWL2로 표현해 출처 정보를 표현·교환하기 위한 클래스·속성·제약을 정의하며 도메인별로 확장할 수 있다. 네임스페이스는 `http://www.w3.org/ns/prov#`.
- **세 핵심 클래스**: `prov:Entity`(실제·디지털·개념·가상 어느 것이든 일부 고정된 측면을 가진 것), `prov:Activity`(시간에 걸쳐 일어나며 엔티티에 작용하거나 함께하는 것), `prov:Agent`(활동·엔티티의 존재·다른 에이전트의 활동에 책임이 있는 것). 개념 자체는 [PROV 엔티티·활동·에이전트](#prov-entity-activity-agent) 참고.
- **시작점 용어(Starting Point terms)**: 클래스를 잇는 기본 속성들 — `prov:wasGeneratedBy`, `prov:used`, `prov:wasDerivedFrom`, `prov:wasAttributedTo`, `prov:wasAssociatedWith`.
- **확장 용어**: `prov:Person`, `prov:Collection`, `prov:Bundle` 같은 하위 클래스와 `prov:wasRevisionOf`, `prov:specializationOf` 같은 세분 관계.
- **한정 용어(Qualified terms)**: 관계를 더 자세히 서술하려고 중간 클래스를 쓴다. 예: `prov:qualifiedUsage`가 `prov:Usage` 인스턴스를 가리키고 그 인스턴스가 `prov:atTime` 같은 속성을 가질 수 있다.
- **예시 표기(Turtle)**: 아래 예는 개념을 보이기 위해 내가 쓴 단순 예시이며 `rdflib`로 파싱해 문법이 유효함(9개 트리플)을 확인했다.
- **쓰임(일반 해석)**: 데이터셋·모델 카드의 출처를 RDF로 내보내 지식 그래프와 합치거나 SPARQL로 "이 모델이 어떤 데이터에서 파생됐나"를 질의한다. 실행 시 자동 발행은 OpenLineage가 더 흔하고, PROV-O는 표준 어휘로의 변환·교환에 쓰인다.
- **한계**: RDF·SPARQL 환경이 없는 팀에는 무겁다. 이 노드는 개요 수준이다.

## 그림으로 보기
```mermaid
flowchart LR
R["report: prov:Entity"] -->|"prov:wasGeneratedBy"| W["writing: prov:Activity"]
W -->|"prov:used"| N["notes: prov:Entity"]
R -->|"prov:wasAttributedTo"| A["alice: prov:Agent"]
W -->|"prov:wasAssociatedWith"| A
```

## 예시
```turtle
@prefix prov: <http://www.w3.org/ns/prov#> .
@prefix :     <http://example.org#> .
:model_v3 a prov:Entity ;
    prov:wasGeneratedBy :train_run_812 ;
    prov:wasDerivedFrom :dataset_2026_11 .
:train_run_812 a prov:Activity ;
    prov:used :dataset_2026_11 ;
    prov:wasAssociatedWith :ml_platform_team .
:ml_platform_team a prov:Agent .
```
(가상의 모델 출처 예시.)

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| PROV-DM | 개념 모델(무엇을 표현하나) |
| PROV-O | OWL2·RDF 어휘(어떻게 적나) |
| PROV-N | 사람이 읽는 표기법 |
| [OpenLineage](#openlineage) | 실행 중 발행되는 계보 이벤트 사양 |

## 더 읽을거리
- [W3C: PROV-O](https://www.w3.org/TR/prov-o/) — 클래스, 시작점 용어, 확장·한정 용어
- [W3C: PROV Primer](https://www.w3.org/TR/prov-primer/) — 개념과 관계의 쉬운 설명
