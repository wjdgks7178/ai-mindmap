# 수준의 RLE 인코딩

> Parquet은 반복·정의 수준을 **RLE(연속 반복 압축)** 로 저장한다. BIT_PACKED 방식은 RLE에 대체되어 지금은 쓰지 않는다.

## 쉽게 말하면
"0,0,0,0,0,1" 대신 "0이 5번, 1이 1번"으로 적는 요약 방식이다. 수준 값은 같은 숫자가 길게 이어지는 경우가 많아 잘 줄어든다.

## 자세히
(Parquet 중첩 인코딩 문서 직접 확인.)
- 수준 값은 열의 모든 값에 대해 저장되며 최대 수준이 비트 폭을 정한다.
- 허용 인코딩은 BIT_PACKED, RLE였으나 **현재는 RLE만** 사용(RLE가 BIT_PACKED를 대체).
- null이 거의 없고 단순한 열은 수준이 대부분 같은 값이라 압축 이득이 크다.
- 이는 딕셔너리의 ID 저장에 쓰이는 [RLE/비트패킹 하이브리드](#rle-bit-packing-hybrid)와 같은 계열이다.

## 그림으로 보기
```mermaid
flowchart LR
  A["수준: 1 1 1 1 0 1 1"] --> B["RLE: 1×4, 0×1, 1×2"]
```

## 예시
평평한 열(중첩 없음)은 수준이 모두 0이라 거의 공간을 쓰지 않는다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| RLE | 같은 값 연속을 길이로 요약 |
| BIT_PACKED | 수준을 비트 폭대로 이어 붙임(현재 미사용) |

## 더 읽을거리
- [Parquet: Nested Encoding](https://parquet.apache.org/docs/file-format/nestedencoding/) — 직접 읽음.
