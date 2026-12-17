# MongoDB $expr 연산자

> `find`의 조건 안에서 **집계 표현식**을 쓰게 해 주는 연산자. 같은 문서의 **두 필드를 서로 비교**하거나 `$cond` 같은 조건 로직을 넣을 수 있다. JavaScript를 실행하는 `$where`보다 빠르고 안전한 대안이다.

## 쉽게 말하면
엑셀에서 "A열 값이 B열 값보다 큰 행만 보기"를 하려면 수식 열이 필요하다. 일반 필터는 "A열 > 100"처럼 **상수와 비교**만 하는데, `$expr`은 필터 안에서 **수식(열끼리 비교, 조건 계산)**을 쓰게 해 준다.

## 자세히
(MongoDB 문서 `$expr`, `$where`, 직접 읽음)
- **문법**: `{ $expr: { <표현식> } }`. 표현식 안에서 `"$필드명"`은 현재 문서의 필드를 가리킨다.
- **두 필드 비교 예**: 시청자 평점이 평론가 평점보다 높은 영화
  ```javascript
  db.movies.find({ $expr: { $gt: ["$tomatoes.viewer.rating", "$tomatoes.critic.rating"] } })
  ```
- **조건 로직 예**: `$cond`·`$multiply`·`$gte`를 조합해 "투표 수 1000 이상이면 평점 그대로, 아니면 절반"으로 가중 점수를 계산해 9보다 큰 영화만 필터. 계산 점수는 **필터링에만** 쓰이고 반환 문서는 원본 그대로.
- **인덱스 주의(문서 서술 범위)**: 문서는 `$lookup` 하위 파이프라인의 `$match`(let 변수) 안에서 `$eq/$lt/$lte/$gt/$gte`가 대상 컬렉션 인덱스를 쓸 수 있다고 설명한다. **필드와 상수 비교**일 때만이고, `$a`와 `$b` 같은 필드끼리 비교는 인덱스를 못 쓰며, 멀티키·부분·희소 인덱스는 쓰지 않는다.
- **`$where`와의 비교(`$where` 문서)**: `$where`는 JavaScript 식·함수를 **모든 문서에 대해 실행**해 인덱스를 못 쓰고 컬렉션 스캔이 필요하다. 표준 연산자를 먼저 평가하므로 가능하면 표준 연산자와 함께 쓴다. **JS를 쓰지 않는 `$expr` 연산자가 더 빠르므로 우선**하고, 사용자 정의 JS가 꼭 필요하면 `$expr` 안의 **`$function`**을 쓴다. 서버 측 JS를 쓰지 않는다면 `security.javascriptEnabled`나 `--noscripting`으로 **비활성화**하라고 권한다(JS는 기본 활성).
- **보안 연결(해석)**: `$where`는 입력이 JS로 실행되는 구문 주입의 통로가 되므로 `$expr`로 대체하고 JS를 꺼 두면 공격 면이 줄어든다 → [연산자 주입](#operator-injection).
- **버전**: `$expr` 페이지에 "Changed in version 5.0" 표시(내용 설명 없음), 문서는 9.0 기준. `$where`는 6.0에서 JS 엔진이 MozJS-60→91로 바뀌어 일부 비표준 함수가 제거됨.

## 그림으로 보기
```mermaid
flowchart LR
    Q["find 조건"] --> E["$expr: 집계 표현식"] --> C["필드 간 비교·조건 계산"] --> R["일치 문서 반환"]
```
```mermaid
flowchart TD
    N["필드 vs 필드 비교 필요"] --> U{"사용자 정의 JS 필요?"}
    U -->|"아니오"| X["$expr + 표준 연산자"]
    U -->|"예"| F["$expr + $function"]
    U -->|"레거시"| W["$where: 인덱스 불가, JS 활성 필요"]
```

## 예시
- 재고 부족 상품: `db.items.find({ $expr: { $lt: ["$stock", "$reorderLevel"] } })` — 한 문서의 두 필드 비교(조건 형태는 문서의 비교 예와 동일한 방식).
- 할인가가 원가보다 크면 오류 데이터: `{ $expr: { $gt: ["$salePrice", "$price"] } }`.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [`$where`](#mongodb-where-operator) | JS 실행, 인덱스 불가, 보안 위험 |
| 일반 쿼리 연산자(`$gt` 등) | 상수와 비교, 인덱스 활용 쉬움 |
| `$function` | `$expr` 안에서 쓰는 사용자 정의 JS |
| [연산자 주입](#operator-injection) | 입력으로 연산자를 끼워 넣는 공격 |

## 더 읽을거리
- [$expr (MongoDB Docs)](https://www.mongodb.com/docs/manual/reference/operator/query/expr/) — 필드 비교·조건 로직·인덱스 주의(직접 읽음).
- [$where (MongoDB Docs)](https://www.mongodb.com/docs/manual/reference/operator/query/where/) — 성능·JS 비활성화·대안(직접 읽음).
