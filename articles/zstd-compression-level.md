# zstd 압축 수준

> ZSTD는 Parquet이 지원하는 코덱 중 하나로, **압축 수준(level)** 을 올릴수록 파일이 작아지고 압축 시간이 늘어나는 절충을 한다.

## 쉽게 말하면
짐을 얼마나 꽉 눌러 싸느냐의 문제다. 꽉 싸면 부피는 줄지만 싸는 데 시간이 든다.

## 자세히
(Parquet 압축 문서 직접 확인. 문서는 수준 값을 다루지 않고 Zstandard 라이브러리를 기준으로 하라고만 한다.)
- 코덱 정의: ZSTD는 RFC 8878을 따르고 Zstandard 라이브러리가 권위 있는 기준이다.
- 수준·속도·크기의 정확한 수치는 이 문서에 없으므로 쓰는 엔진의 설정을 확인한다(예: pyarrow `compression_level`).
- 일반 경험칙(출처 미확인, 주장 수준): 높은 수준은 쓰기 비용이 늘고 읽기 비용은 크게 안 늘며, 읽기가 많은 데이터에 유리하다.
- 열마다 다른 코덱을 줄 수도 있다([열별 압축](#per-column-compression)).

## 그림으로 보기
```mermaid
flowchart LR
  L1["낮은 수준"] --> S1["빠름·파일 큼"]
  L2["높은 수준"] --> S2["느림·파일 작음"]
```

## 예시
```python
pq.write_table(t, "a.parquet", compression="zstd", compression_level=5)
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| snappy | 빠르고 압축률 낮음 |
| zstd | 수준으로 절충 조절 |
| gzip | 널리 호환, 쓰기 비용 큼 |

## 더 읽을거리
- [Parquet: Compression](https://parquet.apache.org/docs/file-format/data-pages/compression/) — 직접 읽음.
