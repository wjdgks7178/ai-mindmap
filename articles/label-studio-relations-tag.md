# Relations 태그

> Label Studio에서 이미 라벨 붙인 두 구간(영역) 사이의 관계에 값을 붙이는 `<Relations>` 태그다. 문장 안 두 구간이 "비슷함/다름"처럼 어떤 관계인지 표시하는 데 쓴다.

## 쉽게 말하면
책에 형광펜으로 표시한 두 부분 사이에 화살표를 그리고 "이 둘은 비슷하다"라고 적는 것이다. 형광펜(영역 라벨)이 먼저 있고 그 둘을 잇는 화살표에 이름을 붙이는 일이 Relations다.

## 자세히
(Label Studio 공식 Relations 태그 문서를 직접 읽고 확인. 파싱 확인은 이 환경에서 실행.)
- **목적**: 라벨링한 두 영역 사이의 관계에 여러 값 중 하나를 적용한다. 오디오, 이미지, HTML, 단락, 텍스트, 시계열, 비디오 데이터에서 동작한다고 문서가 말한다.
- **정의 방법**: `<Relations>` 블록 안에 값마다 `<Relation value="..."/>`를 하나씩 넣는다. 문서의 예는 "similar"와 "dissimilar" 두 값이다.
- **매개변수**: 문서에는 `choice`(`single` 또는 `multiple`, 기본 `single`) 하나만 나온다. 한 관계에 값을 하나만 고를지 여러 개 고를지를 정한다. 문서에는 `hotkey` 매개변수가 언급되지 않는다.
- **문서의 예 설정**: 텍스트 `<Text name="txt-1" value="$text"/>`에 `<Labels name="lbl-1" toName="txt-1">`로 "Relevant/Not Relevant" 라벨을 붙이고, 위쪽에 `<Relations>`로 `similar`·`dissimilar`를 정의한다. 이 설정을 XML 파서로 읽으면 Relation 값 2개와 Label 값 2개가 나온다(직접 확인).
- **문서에 없는 것(미확인)**: NER(개체명) 관계 라벨링 예, 내보내기 데이터에서 관계 결과가 어떤 형식인지는 이 페이지에 없어 확인하지 못했다. 관계를 쓰려면 먼저 영역 라벨(Labels)이 있어야 하므로 [Text NER 설정](#label-studio-text-ner-config)을 거친다(제안).
- **설계 팁(제안)**: 관계 값은 3~7개로 작게 시작하고 방향이 있는 관계(A가 B를 일으킴)는 값 이름에 방향을 넣어 모호함을 줄인다.

## 그림으로 보기
```mermaid
flowchart LR
  A["영역 A<br/>Labels로 표시"] -->|"Relation: similar"| B["영역 B<br/>Labels로 표시"]
```
```mermaid
flowchart TD
  R["Relations 블록"] --> V1["Relation value=similar"]
  R --> V2["Relation value=dissimilar"]
  R --> C["choice=single(기본) 또는 multiple"]
```

## 예시
- 계약서 두 조항이 "충돌/보완"인지 표시하려고 조항 구간에 `Labels`를 달고 `Relation value="충돌"`, `"보완"`을 정의한다.
- 교육 활용: 두 문장을 형광펜으로 표시하고 관계 이름을 붙이는 종이 실습 뒤에 도구로 옮겨 본다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| Labels | 구간 자체에 붙이는 라벨 |
| Relations | 두 구간 사이의 관계에 붙이는 값 |
| Choices | 객체 전체(또는 영역)의 분류 |

## 더 읽을거리
- [Label Studio Relations 태그 문서](https://labelstud.io/tags/relations) — Relation 정의, choice 매개변수, 예 설정.
