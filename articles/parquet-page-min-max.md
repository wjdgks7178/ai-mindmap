# Parquet 페이지 min/max

> Parquet은 컬럼 데이터를 **페이지(page)** 단위로 나누고, 선택적 메타데이터인 **페이지 인덱스(ColumnIndex·OffsetIndex)** 에 페이지마다 min/max를 적어 둔다. 조건에 안 맞는 페이지는 읽지 않고 건너뛸 수 있다.

## 쉽게 말하면
두꺼운 사전의 각 쪽 모서리에 "이 쪽은 '가'~'나' 단어"라고 적어 둔 색인 띠를 붙인 것과 같다. 단어를 찾을 때 띠만 훑어 해당 쪽만 펼치면 된다. 파일 전체의 min/max만 있으면 사전 전체를 한 덩어리로 볼 수밖에 없지만, 쪽별 띠가 있으면 훨씬 잘게 건너뛴다.

## 자세히
(Apache Parquet 공식 문서 "Page Index" 페이지를 직접 읽었다.)
- **구성**: `parquet.thrift`에 정의된 선택적 구조 두 개. **ColumnIndex**는 페이지별 min/max 한계값을 담아 조건에 맞을 수 있는 페이지를 찾는 데 쓴다. **OffsetIndex**는 행 위치를 페이지에 대응시켜, 한 컬럼에서 맞는 행을 찾으면 다른 컬럼의 해당 행 페이지를 바로 가져오게 한다.
- **스킵 방법**: 값이 정렬된 컬럼이면 min/max를 이진 탐색할 수 있고, 정렬되지 않았으면 순차로 훑는다. 작성자는 정확한 값 대신 **실제 값을 포함하는 더 짧은 경계값**을 저장할 수 있어 인덱스가 작아진다(그래서 경계가 느슨할 수 있다).
- **이전 방식과의 차이**: 예전에는 통계가 ColumnChunk(`ColumnMetaData`)와 각 페이지 헤더(`DataPageHeader`)에 있었다. 페이지를 건너뛸지 보려면 페이지 헤더를 읽어야 해 컬럼 데이터 대부분에 접근해야 했다. 페이지 인덱스는 이 정보를 **푸터 근처의 별도 구조**로 옮겨, 선택 스캔을 안 하는 리더는 비용을 안 낸다.
- 문서는 도입된 포맷 버전과 null 개수는 언급하지 않는다.
- **데이터 스킵과의 관계(해석)**: Delta의 파일별 min/max([데이터 스킵 통계](#data-skipping-statistics))가 **파일 단위**라면, Parquet 페이지 인덱스는 **파일 안 페이지 단위**의 더 잘은 스킵이다. 정렬·클러스터링이 잘 돼 있을수록 둘 다 효과가 크다([범위 겹침](#min-max-range-overlap)).

## 그림으로 보기
```mermaid
flowchart TD
  Q["조건: 날짜 = 12월 13일"] --> CI["ColumnIndex<br/>페이지별 min/max 검사"]
  CI --> P2["맞을 수 있는 페이지만"]
  P2 --> OI["OffsetIndex로 다른 컬럼<br/>같은 행 위치 읽기"]
```
```mermaid
flowchart LR
  F["Parquet 파일"] --> RG["행 그룹"]
  RG --> CC["컬럼 청크"]
  CC --> PG["페이지 여러 개"]
  PG --> IDX["페이지 인덱스: min/max + 오프셋"]
```

## 예시
- 날짜순으로 정렬해 저장한 로그의 `date` 컬럼은 페이지별 날짜 범위가 거의 안 겹치므로 특정 하루 조회 시 대부분의 페이지를 건너뛴다.
- 같은 데이터를 무작위 순서로 저장하면 모든 페이지가 전 기간을 포함해 건너뛸 페이지가 거의 없다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 행 그룹 통계 | 행 그룹(큰 덩어리) 단위 min/max |
| 페이지 인덱스 | 페이지 단위 min/max, 푸터 근처에 별도 저장 |
| [Delta 파일별 통계](#data-skipping-statistics) | 파일 단위 min/max |
| [Parquet 행 그룹 크기](#parquet-row-group-size) | 덩어리 크기 설계 |

## 더 읽을거리
- [Parquet Page Index — parquet.apache.org](https://parquet.apache.org/docs/file-format/pageindex/) — ColumnIndex/OffsetIndex 정의(직접 읽음)
