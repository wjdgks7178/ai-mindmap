# SPARQL

> 그래프 형태의 데이터(주어-서술어-목적어 "삼중항")를 **질의하는 언어**. 위키데이터의 Wikidata Query Service(query.wikidata.org)에서 "고양이의 예시 항목 모두 찾기"처럼 구조화된 질문을 던질 때 쓴다. SQL이 표를 묻는 언어라면 SPARQL은 연결된 사실을 묻는 언어다.

## 쉽게 말하면
도서관 카드 대신 "누가-무엇을-어떻다"는 짧은 문장 카드가 수억 장 있다고 하자. SPARQL은 "주어가 ?x이고 서술어가 '종류'이며 목적어가 '고양이'인 카드를 모두 찾아라"처럼 빈칸이 있는 문장 틀을 주고 맞는 카드를 모으는 방법이다.

## 자세히
(출처: Wikidata "SPARQL tutorial" 열람 2026-12-31. 예시 질의는 문서의 패턴을 바탕으로 한 것이고 Q146이 무엇인지는 문서에 없다.)
- **삼중항(triple)**: Wikidata의 정보는 삼중항으로 저장되고, 질의에서도 삼중항을 나열한다. 삼중항은 주어, 서술어, 목적어로 읽히는 "문장"이며 끝에 마침표를 찍는다.
- **기본 구조**: `SELECT`는 돌려줄 변수를 적고(변수는 `?`로 시작), `WHERE`는 조건, 주로 삼중항을 적는다.
- **접두사**: `wd:`는 위키데이터 항목(Q 번호), `wdt:`는 "참(truthy)" 속성 형태를 가리킨다. 변수에는 접두사가 없다. 항목 번호는 [Q번호 식별자](#qid-identifier)다.
- **레이블 서비스**: `SERVICE wikibase:label`을 쓰면 각 `?foo`에 대해 `?fooLabel` 변수를 얻어 식별자 대신 읽을 수 있는 이름이 나온다.
- **실행 위치**: Wikidata Query Service에서 실행한다.
- **예시 질의(문서 패턴 응용)**:
  ```
  SELECT ?cat ?catLabel
  WHERE {
    ?cat wdt:P31 wd:Q146.
    SERVICE wikibase:label { bd:serviceParam wikibase:language "[AUTO_LANGUAGE],mul,en". }
  }
  ```
  P31은 "~의 인스턴스(instance of)"를 뜻하는 속성이다(일반 지식). Q146이 가리키는 항목은 질의 전에 위키데이터에서 확인해야 한다.
- **AI와의 연결(일반 지식)**: 지식 그래프에서 사실을 가져와 LLM 답변을 검증·보강하거나, 질문을 SPARQL로 번역하는 시맨틱 파싱 과제([계산 의미론](#computational-semantics))의 대상이 된다.
- **주의**: 질의가 복잡하거나 결과가 너무 크면 서비스 제한 시간에 걸릴 수 있다(일반 지식).

## 그림으로 보기
```mermaid
flowchart LR
    S["주어 ?cat"] -->|"서술어 wdt:P31"| O["목적어 wd:Q146"]
```

```mermaid
flowchart TD
    Q["SPARQL 질의"] --> E["Wikidata Query Service"] --> T["삼중항 저장소"] --> R["결과 표"]
```

## 예시
```sparql
SELECT ?item ?itemLabel
WHERE {
  ?item wdt:P31 wd:Q146.
  SERVICE wikibase:label { bd:serviceParam wikibase:language "ko,en". }
}
LIMIT 10
```
- 교육: Wikidata Query Service에서 위 예시를 실행해 보고, `LIMIT`, `wd:` 번호를 바꿔 결과가 어떻게 달라지는지 확인하게 한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| SPARQL | 그래프(삼중항) 질의 언어 |
| SQL | 표(테이블) 질의 언어 |
| [위키데이터](#wikidata) | SPARQL로 질의하는 구조화 지식베이스 |
| Cypher | 속성 그래프 DB(Neo4j)의 질의 언어 |
| 벡터 검색 | 의미 유사도로 찾음, SPARQL은 정확한 구조로 찾음 |

## 더 읽을거리
- [Wikidata:SPARQL tutorial](https://www.wikidata.org/wiki/Wikidata:SPARQL_tutorial) — 삼중항·SELECT·접두사·레이블.
- [Wikidata Query Service](https://query.wikidata.org/) — 질의 실행 화면.
