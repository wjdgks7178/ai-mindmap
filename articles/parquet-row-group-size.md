# Parquet row group 크기

> Parquet 문서는 **큰 row group(512MB~1GB)** 을 권한다. 클수록 큰 순차 I/O가 가능하지만 쓰기 때 버퍼가 더 필요하다.

## 쉽게 말하면
책을 장 단위로 묶을 때 장이 크면 한 번에 쭉 읽기 좋지만, 쓰는 동안 책상에 펼쳐 둘 공간이 많이 필요하다.

## 자세히
(Parquet 설정 문서 직접 확인.)
- 권장: row group **512MB~1GB**. 큰 row group → 큰 컬럼 청크 → 큰 순차 읽기.
- 단점: 쓰기 경로에서 버퍼를 더 쓰거나 2패스 쓰기가 필요.
- 읽는 쪽이 row group 전체를 읽을 수 있으므로 **한 row group이 HDFS 블록 하나에 들어가게** 하라고 권한다. 최적 예: row group 1GB, HDFS 블록 1GB, 파일당 블록 1개.
- 데이터 페이지 크기는 절충이다. 작은 페이지는 점 조회에, 큰 페이지는 메타데이터·압축에 유리하다. 현재 문서는 예전의 8KB 권고를 쓰지 않는다.
- 델타 레이크 파일 크기 목표와는 [별개 개념](#parquet-data-page-size)이다.

## 그림으로 보기
```mermaid
flowchart TD
  F["Parquet 파일"] --> RG1["row group 1 (512MB~1GB)"]
  F --> RG2["row group 2"]
  RG1 --> CC["컬럼 청크들"]
  CC --> PG["페이지들"]
```

## 예시
```python
pq.write_table(t, "a.parquet", row_group_size=1_000_000)  # 행 수 기준
```
(pyarrow는 행 수 단위로 지정하므로 바이트 목표와 환산이 필요하다.)

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| row group | 파일 안의 행 묶음, 통계 단위 |
| 페이지 | row group 안 열 조각, 압축 단위 |
| 파일 크기 | 여러 row group의 합 |

## 더 읽을거리
- [Parquet: Configurations](https://parquet.apache.org/docs/file-format/configurations/) — 직접 읽음.
