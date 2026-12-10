# LZ4_RAW vs LZ4

> Parquet의 `LZ4` 코덱은 **폐기 권고**이고, 호환되는 대체는 LZ4 블록 형식을 쓰는 `LZ4_RAW`다.

## 쉽게 말하면
같은 이름의 포장 방식이 회사마다 조금씩 달라 서로 못 푼다면, 표준 규격 하나로 다시 정해야 한다. LZ4_RAW가 그 표준 규격이다.

## 자세히
(Parquet 공식 압축 문서 직접 확인.)
- `LZ4`: Hadoop 압축 라이브러리에서 물려받은 **문서화되지 않은 프레이밍**을 쓴다. 문서는 작성기(writer) 구현자에게 이 코덱을 폐기하라고 강하게 권한다.
- `LZ4_RAW`: LZ4 **블록 형식**을 사용하는 상호운용 가능한 대체.
- 다른 코덱: UNCOMPRESSED, SNAPPY, GZIP(RFC 1952), LZO, BROTLI(RFC 7932), ZSTD(RFC 8878).
- 실무: 새 파일을 쓸 때 LZ4가 필요하면 LZ4_RAW를 선택하고, 읽는 엔진이 지원하는지 확인한다.

## 그림으로 보기
```mermaid
flowchart LR
  A["LZ4 (폐기 권고)"] -->|대체| B["LZ4_RAW (블록 형식)"]
  A --> C["Hadoop 프레이밍: 문서 없음"]
```

## 예시
```python
# pyarrow 예: 압축 코덱 지정
import pyarrow.parquet as pq
pq.write_table(table, "a.parquet", compression="zstd")
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| LZ4 | 폐기 권고, 프레이밍 불명확 |
| LZ4_RAW | 블록 형식, 상호운용 |
| [zstd](#zstd-compression-level) | 압축률 높은 다른 선택지 |

## 더 읽을거리
- [Parquet: Compression](https://parquet.apache.org/docs/file-format/data-pages/compression/) — 직접 읽음.
