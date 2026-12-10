# 반복 수준 (repetition level)

> Parquet 중첩 열에서 값마다 **어느 반복(repeated) 필드에서 되풀이가 일어났는지**를 적는 숫자. 리스트의 경계를 복원하는 데 쓴다.

## 쉽게 말하면
목차에서 "1.1, 1.2, 2.1"처럼 번호가 이어질 때, 새 장이 시작됐는지 같은 장의 다음 절인지를 알려 주는 표시다.

## 자세히
(Parquet 중첩 인코딩 문서 직접 확인.)
- 반복 수준은 경로상 **어느 반복 필드에서 값이 반복되는지**를 나타낸다. 수준 0은 새 레코드의 시작이다(일반 설명).
- 최대 수준은 스키마의 반복 중첩 깊이에서 정해지고 값마다 저장된다.
- Dremel 방식(Google, Communications of the ACM 54, 2011)이 원조이며 Parquet이 이를 채택했다.
- 정의 수준과 함께 있어야 null·빈 리스트·여러 리스트를 구분해 복원할 수 있다([빈 리스트 vs null](#empty-list-vs-null-list)).

## 그림으로 보기
```mermaid
flowchart LR
  R["레코드: tags = [a,b], [c]"] --> V["값 a b c"]
  V --> L["반복 수준: 0 1 0"]
```

## 예시
`tags: [x, y]` 레코드 다음에 `tags: [z]` 레코드가 오면 값 x(0), y(1: 같은 리스트 안), z(0: 새 레코드).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 반복 수준 | 리스트가 이어지는지 |
| [정의 수준](#definition-level) | null이 어디서 생겼는지 |

## 더 읽을거리
- [Parquet: Nested Encoding](https://parquet.apache.org/docs/file-format/nestedencoding/) — 직접 읽음.
