# CLUSTER BY AUTO

> `CLUSTER BY AUTO`는 Databricks가 **테이블의 질의 이력을 보고 liquid clustering 키를 스스로 고르고 바꿔 주는** 설정이다. 사람이 키 열을 정하지 않아도 되지만, 예측 최적화(predictive optimization)가 켜져 있어야 한다.

## 쉽게 말하면
도서관 사서에게 "서가 정리 기준은 사람들이 실제로 많이 찾는 방식에 맞춰 알아서 정해 주세요"라고 맡기는 것과 같다. 사서는 대출 기록을 보다가 기준을 바꿔 봤자 이득이 정리 비용보다 클 때만 서가를 다시 꽂는다.

## 자세히
(Databricks 공식 문서 "Use automatic liquid clustering"를 직접 읽었다. 문서 기준이며 버전·조건은 바뀔 수 있다.)
- **요구 조건**: Unity Catalog **관리형** Delta 테이블 + Databricks Runtime 15.4 LTS 이상, **predictive optimization 활성화**. 관리형 Iceberg v3는 Runtime 18 LTS 이상, v2는 지원 안 됨.
- **키 고르는 법**: 테이블의 **과거 질의 워크로드**를 분석해 후보 열을 찾고, 질의 패턴이나 데이터 분포가 바뀌면 다시 고른다. 기대되는 data skipping 절감이 재클러스터링 비용보다 클 때만 키를 바꾼다.
- **키가 안 골라지는 경우**: 작은 테이블, 이미 잘 클러스터된 테이블, 거의 조회되지 않는 테이블, 15.4 LTS 미만 런타임. 이유는 Catalog Explorer History 탭의 `AUTO LIQUID` 행("Not applied")에서 본다.
- **켜고 끄기**
  - 새 테이블: `CREATE OR REPLACE TABLE t (...) CLUSTER BY AUTO;`
  - 기존 테이블: `ALTER TABLE t CLUSTER BY AUTO;`
  - 시작 힌트: 먼저 `ALTER TABLE t CLUSTER BY (col1, col2);` 후 `... CLUSTER BY AUTO;`
  - 끄기: `ALTER TABLE t CLUSTER BY NONE;`
- **함정**: `CREATE OR REPLACE`를 `CLUSTER BY AUTO` 없이 실행하면 자동 클러스터링이 꺼지고 선택된 열도 사라진다.
- **확인**: `DESCRIBE TABLE`/`SHOW TBLPROPERTIES`에서 `clusterByAuto`(true 여부)와 `clusteringColumns`(현재 키).
- 스트리밍 테이블·구체화 뷰 정의에도 쓸 수 있고, DataFrame 쓰기는 `clusterByAuto` 옵션(Python은 Runtime 16.4 LTS 이상).

## 그림으로 보기
```mermaid
flowchart LR
  Q["질의 이력"] --> PO["예측 최적화 분석"]
  PO --> D{"절감 > 재정리 비용?"}
  D -- 예 --> K["클러스터링 키 선택·변경"]
  D -- 아니오 --> N["키 유지·미적용"]
```
```mermaid
flowchart TD
  M["수동: 사람이 키 지정"] --> A["ALTER ... CLUSTER BY col"]
  B["자동: CLUSTER BY AUTO"] --> C["Databricks가 키 선택"]
  A -. 전환 .-> B
  B -. "CLUSTER BY NONE" .-> O["클러스터링 해제"]
```

## 예시
- 신규 로그 테이블: `CREATE TABLE logs (...) CLUSTER BY AUTO;`로 시작해 몇 주 뒤 `DESCRIBE`로 어떤 키가 골라졌는지 확인한다.
- 벤치마크 확인용: 대표 질의를 돌린 뒤 `OPTIMIZE table_name EXTENDED`로 키를 즉시 선택해 본다(공식 문서의 PoC 안내).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [Liquid clustering](#liquid-clustering) | 기법 자체. AUTO는 키 선택을 자동화하는 옵션 |
| [예측 최적화](#predictive-optimization) | AUTO가 동작하는 전제(키 선택·재클러스터링 실행) |
| `CLUSTER BY (col)` | 사람이 키를 고정 |
| [OPTIMIZE FULL](#optimize-full-recluster) | 기존 데이터를 새 키로 다시 정리하는 명령 |

## 더 읽을거리
- [Use automatic liquid clustering — Databricks 문서](https://docs.databricks.com/aws/en/tables/automatic-liquid-clustering) — 요건·문법·한계(직접 읽음)
- [Announcing Automatic Liquid Clustering — Databricks 블로그](https://www.databricks.com/blog/announcing-automatic-liquid-clustering) — 발표 배경(검색 결과로 확인)
