# 압축 vs 인코딩

> Parquet에서 **인코딩**은 값의 표현 방식을 바꾸는 단계(딕셔너리·RLE 등), **압축**은 인코딩된 페이지 바이트를 코덱으로 줄이는 단계다.

## 쉽게 말하면
문장을 약어로 줄여 쓰는 것(인코딩)과, 그 쪽지를 다시 진공 포장하는 것(압축)의 차이다.

## 자세히
(Parquet 압축·인코딩 문서 직접 확인.)
- 인코딩 예: PLAIN, RLE_DICTIONARY. 열의 데이터 특성을 활용한다.
- 압축 예: SNAPPY, GZIP, ZSTD, LZ4_RAW. 문서에 따르면 딕셔너리·데이터 **페이지의 데이터 블록**을 압축한다.
- 둘은 함께 적용된다: 값 → 인코딩 → 페이지 → 압축.
- 인코딩이 이미 잘 줄이면 압축 이득은 줄 수 있다(일반 경험칙).

## 그림으로 보기
```mermaid
flowchart LR
  A["값"] --> B["인코딩"]
  B --> C["페이지"]
  C --> D["압축 코덱"]
  D --> E["파일"]
```

## 예시
`status` 열: 딕셔너리 인코딩 + snappy 압축.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 인코딩 | 값 표현 변경, 열 특성 기반 |
| 압축 | 바이트 열을 코덱으로 축소 |

## 더 읽을거리
- [Parquet: Compression](https://parquet.apache.org/docs/file-format/data-pages/compression/) — 직접 읽음.
- [Parquet: Encodings](https://parquet.apache.org/docs/file-format/data-pages/encodings/) — 직접 읽음.
