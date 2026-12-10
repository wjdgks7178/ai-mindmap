# 파일 크기 자동 조정

> `targetFileSize`를 지정하지 않으면 Databricks가 **테이블 크기에 따라 목표 파일 크기를 256MB~1GB로 자동 정한다**.

## 쉽게 말하면
작은 가게는 상자를 작게, 큰 창고는 큰 상자를 쓰는 것과 같다.

## 자세히
(Databricks 문서 직접 확인.)
| 테이블 크기 | 목표 파일 크기 |
|---|---|
| 2.56TB 미만 | 256MB |
| 2.56~10TB | 256MB에서 1GB로 선형 증가 |
| 10TB 초과 | 1GB |
- 문서 예: 3TB→307MB, 5TB→512MB, 7TB→716MB, 10TB→1GB.
- 목표가 커져도 **기존 파일은 다시 최적화되지 않아**, 큰 테이블에도 목표보다 작은 파일이 남을 수 있다. 정리하려면 고정 `targetFileSize`를 지정한다.
- 자동 압축 옵션 `auto`는 이 목표 튜닝을 쓰는 설정이다.

## 그림으로 보기
```mermaid
flowchart LR
  A["< 2.56TB"] --> A1["256MB"]
  B["2.56~10TB"] --> B1["256MB→1GB 선형"]
  C["> 10TB"] --> C1["1GB"]
```

## 예시
4TB 테이블이면 대략 256MB와 1GB 사이 값이 목표가 된다(문서의 선형 규칙).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 자동 조정 | 크기 기반, 지정 없을 때 |
| [targetFileSize](#delta-target-file-size-property) | 고정 지정 |

## 더 읽을거리
- [Databricks: Tune file size](https://docs.databricks.com/aws/en/delta/tune-file-size) — 직접 읽음.
