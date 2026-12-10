# 열별 압축 설정

> Parquet은 **열(컬럼 청크) 단위로 압축 코덱을 달리** 줄 수 있어, 열 성격에 맞게 선택할 수 있다.

## 쉽게 말하면
옷은 진공 압축, 책은 그대로 두는 식으로 물건마다 포장을 달리하는 것이다.

## 자세히
(Parquet 압축 문서는 "데이터 블록(딕셔너리·데이터 페이지)을 압축한다"고 설명한다. 열별 지정은 라이브러리 기능으로, 여기서는 일반 설명이다.)
- 압축은 페이지 단위로 이뤄지고 컬럼 청크마다 코덱이 기록된다.
- pyarrow는 `compression={"col_a":"zstd","col_b":"snappy"}`처럼 딕셔너리를 받는다(라이브러리 문서에서 확인 필요).
- 이미 인코딩으로 줄어든 열이나 거의 안 읽는 로그 열을 서로 다르게 설정해 크기·속도를 맞춘다.
- 압축과 인코딩은 서로 다른 단계다([비교](#compression-vs-encoding)).

## 그림으로 보기
```mermaid
flowchart TD
  T["테이블"] --> A["열 A: zstd"]
  T --> B["열 B: snappy"]
  T --> C["열 C: 무압축"]
```

## 예시
```python
pq.write_table(t, "a.parquet", compression={"payload":"zstd","id":"snappy"})
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 열별 압축 | 열마다 코덱 |
| 전체 압축 | 한 코덱으로 일괄 |

## 더 읽을거리
- [Parquet: Compression](https://parquet.apache.org/docs/file-format/data-pages/compression/) — 직접 읽음.
