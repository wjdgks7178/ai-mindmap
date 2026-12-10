# 예측 최적화 (Predictive Optimization)

> Databricks가 Unity Catalog **관리형 테이블**의 `OPTIMIZE`·`VACUUM`·`ANALYZE` 같은 유지보수를 알아서 실행해 주는 기능.

## 쉽게 말하면
사무실 청소를 직원이 일정표로 챙기는 대신, 지저분해진 구역을 알아서 찾아 청소하는 관리 서비스에 맡기는 것이다. 사람이 `OPTIMIZE` 일정을 짜고 놓치는 일이 줄어든다.

## 자세히
(Databricks 공식 문서를 직접 읽었다.)
- **자동으로 하는 일**: `OPTIMIZE`(증분 클러스터링·파일 크기 개선, `ZORDER`는 실행하지 않음), `VACUUM`(참조 안 되는 파일 삭제, 기본 보존 7일), `ANALYZE`(통계 수집), 전문 검색 인덱스 갱신.
- **조건**: Premium 이상 플랜, 지원 리전, SQL 웨어하우스 또는 DBR 12.2 LTS+, **Unity Catalog 관리형 테이블만**(외부 테이블·OpenSharing 수신 테이블 제외).
- **켜는 법**: 계정 관리자가 계정 콘솔 설정에서(기본 활성), 또는 `ALTER CATALOG|SCHEMA|TABLE ... ENABLE | DISABLE | INHERIT PREDICTIVE OPTIMIZATION`. 하위 객체는 상위 설정을 상속한다. `DESCRIBE ... EXTENDED`로 확인.
- **비용**: 서버리스 잡 컴퓨트로 실행되고 서버리스 잡 SKU로 청구된다.
- 자동 Liquid Clustering(키 자동 선택)이 이 기능을 전제로 한다. 켰다면 예약 `OPTIMIZE` 잡은 끈다.

## 그림으로 보기
```mermaid
flowchart LR
  T["관리형 테이블"] --> P["예측 최적화"]
  P --> O["OPTIMIZE"]
  P --> V["VACUUM"]
  P --> A["ANALYZE"]
  O --> C["클러스터링·파일 크기 개선"]
```

## 예시
```sql
ALTER SCHEMA sales ENABLE PREDICTIVE OPTIMIZATION;
DESCRIBE SCHEMA EXTENDED sales;
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 수동 OPTIMIZE 잡 | 사람이 일정 관리 |
| 예측 최적화 | 플랫폼이 필요할 때 자동 실행, 관리형 테이블 한정 |
| [OPTIMIZE FULL](#optimize-full-recluster) | 전체 재정리, 수동 명령 |

## 더 읽을거리
- [Databricks: Predictive optimization](https://docs.databricks.com/aws/en/optimizations/predictive-optimization) — 직접 읽음.
