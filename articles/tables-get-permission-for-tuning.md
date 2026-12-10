# smart tuning에 필요한 권한

> 스마트 튜닝 혜택을 받으려면 기본 테이블과 구체화 뷰 **모두**에 `bigquery.tables.get`·`getData` 권한(BigQuery Data Viewer)이 필요하다.

## 쉽게 말하면
요약본을 쓰려면 요약본과 원본 모두에 열람 권한이 있어야 한다.

## 자세히
(BigQuery 문서 직접 확인.)
- 역할 `roles/bigquery.dataViewer`를 기본 테이블과 구체화 뷰 양쪽에 부여한다. 이 역할이 `bigquery.tables.get`, `bigquery.tables.getData`를 포함한다.
- 권한이 부족하면 쿼리가 뷰의 이점을 못 받는다.
- 보안 측면: 뷰 접근을 원본 접근과 분리하는 설계라면 의도적으로 재작성 혜택을 포기할 수 있다(일반 해석).

## 그림으로 보기
```mermaid
flowchart LR
  U["사용자"] --> P1["기본 테이블 권한"]
  U --> P2["뷰 권한"]
  P1 --> OK["재작성 혜택"]
  P2 --> OK
```

## 예시
분석가 그룹에 두 객체의 dataViewer를 함께 부여.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| dataViewer | 읽기 권한 |
| 재작성 | 두 권한 모두 필요 |

## 더 읽을거리
- [BigQuery: Use materialized views](https://docs.cloud.google.com/bigquery/docs/materialized-views-use) — 직접 읽음.
