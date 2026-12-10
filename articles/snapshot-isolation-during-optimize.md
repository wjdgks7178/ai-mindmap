# OPTIMIZE 중 스냅샷 격리

> OPTIMIZE가 돌아가는 동안에도 **읽기 쿼리는 방해받지 않고**, 압축 전후 결과가 같다.

## 쉽게 말하면
식당이 영업 중에 주방 정리를 해도 손님 메뉴(결과)는 그대로인 것과 같다. 이전 버전 파일은 로그에서 빠질 뿐 읽는 쪽은 그 버전을 계속 본다.

## 자세히
(Databricks OPTIMIZE 문서 직접 확인.)
- OPTIMIZE가 트랜잭션 로그에서 파일을 제거해도 **진행 중인 읽기는 중단되지 않는다**.
- 데이터 자체를 바꾸지 않는 작업이므로 압축 전후 읽기 결과는 같다.
- 이것이 Delta의 스냅샷 격리(버전별 일관된 뷰) 덕분이라는 설명은 일반 개념이며 해당 문서가 세부를 다루지는 않는다.
- 오래된 파일의 실제 삭제는 VACUUM이 맡는다([예측 최적화](#predictive-optimization) 참조).

## 그림으로 보기
```mermaid
sequenceDiagram
  participant R as 읽기 쿼리
  participant L as 트랜잭션 로그
  participant O as OPTIMIZE
  R->>L: 버전 N 스냅샷 읽기
  O->>L: 버전 N+1 커밋 (파일 교체)
  R-->>R: 계속 버전 N으로 완료
```

## 예시
야간 배치 OPTIMIZE 중에도 대시보드 쿼리는 정상 응답한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 스냅샷 격리 | 읽기가 일관된 버전을 봄 |
| 잠금 | 읽기·쓰기를 막음(Delta OPTIMIZE는 읽기를 막지 않음) |

## 더 읽을거리
- [Databricks: OPTIMIZE](https://docs.databricks.com/aws/en/delta/optimize) — 직접 읽음.
