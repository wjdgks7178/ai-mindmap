# 정의 수준 (definition level)

> Parquet 중첩 열에서 **경로상의 선택(optional) 필드가 몇 단계까지 값이 있는지**를 값마다 적어 두는 숫자.

## 쉽게 말하면
주소 필드가 "나라 → 도시 → 거리" 3층인데 거리 정보가 없다면, "도시까지는 있고 거리는 비어 있음"을 층수 2로 표시하는 식이다. 비어 있는 곳이 어느 층인지 알려 주는 표시다.

## 자세히
(Parquet 중첩 인코딩 문서 직접 확인.)
- 정의 수준은 열 경로의 optional 필드 가운데 **몇 개가 정의돼 있는지**를 나타낸다.
- 최대 수준은 스키마에서 중첩 깊이로 계산되며, 그 최대값이 수준 한 개를 저장하는 데 필요한 비트 수를 정한다. 수준은 열의 **모든 값에 대해** 저장된다.
- 값이 최대 정의 수준보다 작으면 그 값은 null(또는 상위가 비어 있음)이다.
- 인코딩: BIT_PACKED 또는 RLE가 가능했으나 현재는 RLE만 쓴다([수준의 RLE](#level-rle-encoding)).
- 반복 수준과 함께 중첩 구조를 평평한 열로 복원한다 → [반복 수준](#repetition-level).

## 그림으로 보기
```mermaid
flowchart TD
  A["a: optional"] --> B["b: optional"]
  B --> C["c: optional 값"]
  C --> L["정의 수준 0~3: 몇 층까지 정의됐나"]
```

## 예시
`address.city.street`에서 street가 null이면 정의 수준 2, city까지 null이면 1, address가 null이면 0(예시 설명).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 정의 수준 | 어디까지 값이 있는지(null 위치) |
| [반복 수준](#repetition-level) | 어느 반복 필드에서 새 항목이 시작하는지 |

## 더 읽을거리
- [Parquet: Nested Encoding](https://parquet.apache.org/docs/file-format/nestedencoding/) — 직접 읽음.
