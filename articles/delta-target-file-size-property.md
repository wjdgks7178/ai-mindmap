# delta.targetFileSize

> Delta 테이블의 **목표 파일 크기**를 직접 지정하는 테이블 속성. OPTIMIZE·클러스터링·자동 압축·최적화된 쓰기가 최선 노력으로 따른다.

## 쉽게 말하면
상자 규격을 정해 주면 포장 팀이 가능한 한 그 크기로 맞춰 준다.

## 자세히
(Databricks 문서 직접 확인.)
- 속성: `delta.targetFileSize`(Iceberg는 `iceberg.targetFileSize`). 값은 바이트 또는 `100mb` 같은 단위. **기본값 없음**.
- 적용: OPTIMIZE, Liquid Clustering, 자동 압축, 최적화된 쓰기에 best-effort.
- Unity Catalog 관리형 테이블에서 SQL 웨어하우스나 DBR 11.3 LTS+이면 **OPTIMIZE만** 이 설정을 따른다.
- 지정하지 않으면 [자동 조정](#file-size-autotune)이 테이블 크기에 맞춰 정한다.

## 그림으로 보기
```mermaid
flowchart TD
  P{"targetFileSize 지정?"} -->|예| U["지정값 우선"]
  P -->|아니오| A["테이블 크기 기반 자동 조정"]
```

## 예시
```sql
ALTER TABLE t SET TBLPROPERTIES (delta.targetFileSize = '256mb');
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| targetFileSize | 직접 지정 |
| [자동 조정](#file-size-autotune) | 지정이 없을 때만 동작 |

## 더 읽을거리
- [Databricks: Tune file size](https://docs.databricks.com/aws/en/delta/tune-file-size) — 직접 읽음.
