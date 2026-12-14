# 과도한 가져오기

> **업무에 필요한 것보다 많은 데이터를 가져오는** 안티패턴. 왕복을 줄이려고 "혹시 필요할지 모르니 다 가져오자"고 하다가 생기며, 불필요한 I/O로 응답이 느려진다. 수다스러운(chatty) API를 고치다가 반대 방향으로 넘치는 경우가 흔하다.

## 쉽게 말하면
이웃에게 소금 한 숟가락이 필요한데 "혹시 모르니" 주방 전체를 통째로 빌려 오는 것과 같다. 옮기는 데 시간이 걸리고, 쓰지도 않을 물건을 들고 다니게 된다.

## 자세히
(Microsoft Azure Architecture Center의 "Extraneous Fetching antipattern"을 2026-12-14에 읽었다.)
- **정의(문서)**: 비즈니스 연산에 필요한 것보다 많은 데이터를 가져와 불필요한 I/O 오버헤드와 응답성 저하를 낳는 설계 결함. 흔히 [Chatty I/O](#chunky-api)를 과하게 보상하려다 생긴다.
- **문서가 든 예 세 가지**
  1. **모든 필드를 가져온 뒤 메모리에서 일부만 사용**: EF로 모든 제품의 전체 정보를 읽은 뒤 `Select`로 Id와 Name만 남긴다.
  2. **집계를 클라이언트에서**: 모든 주문의 합계를 구하려고 전체 레코드를 가져와 메모리에서 합산한다. DB가 할 수 있는 일이다.
  3. **필터가 DB로 번역되지 않음**: `AsEnumerable()` 때문에 `where`가 클라이언트 쪽에서 실행되어 테이블 전체가 올라온다. `AddDays` 같은 함수가 SQL로 매핑되지 않을 때 생긴다.
- **해법(문서)**: ① **필요한 열만 선택**(`Select`를 쿼리에 포함), ② **집계는 DB에서**(`SumAsync`), ③ LINQ가 `IEnumerable`이 아니라 `IQueryable`로 해석되게 하고 DB로 번역 가능한 식으로 바꾸기(`AddDays`를 밖으로 빼서 변수로), ④ 무제한 조회는 **페이지네이션**으로 한 번에 일정 개수(예: 20개)만, ⑤ `SELECT *`와 필터 누락을 점검.
- **측정(문서의 테스트)**: 400 동시 사용자 부하에서 필요한 필드만 가져오도록 고치자 평균 응답이 **4초 → 약 1.3초**, 처리량이 **초당 100 → 350건**. 한 요청당 DB가 80,503바이트를 주었는데 응답은 19,855바이트(약 25%)였다. 집계를 DB로 옮기자 DB에서 가져오는 양이 280KB 이상에서 **53바이트**로 줄고 분당 최대 요청 수가 약 2,000에서 25,000 이상으로 늘었다.
- **탐지(문서)**: DB가 돌려주는 데이터 양과 클라이언트에 반환하는 양의 **비율**을 추적해 큰 격차가 있으면 의심한다. 증상은 높은 지연, 낮은 처리량, 큰 응답이 반복되는 경우.
- **주의(문서)**: DB에 일을 넘기는 것이 항상 최선은 아니다. DB는 범용 애플리케이션 엔진이 아니다(Busy Database 안티패턴).

## 그림으로 보기
```mermaid
flowchart LR
  DB["DB: 80KB 반환"] --> APP["앱이 필요한 20KB만 사용"] --> C["클라이언트"]
  APP -. "나머지 버림" .-> W["낭비된 I/O"]
```
```mermaid
flowchart TD
  F["해법"] --> F1["필요한 열만 SELECT"]
  F --> F2["집계는 DB에서"]
  F --> F3["WHERE로 DB 필터"]
  F --> F4["페이지네이션"]
```

## 예시
```python
# 나쁜 예
rows = db.query("SELECT * FROM products")
names = [r.name for r in rows]
# 개선
names = db.query("SELECT name FROM products LIMIT 20")
```
- AI 에이전트 도구가 한 번에 전체 문서를 반환해 컨텍스트를 낭비하는 경우도 같은 문제다(해석).
- 교육 소재: "혹시 몰라서 다 가져오기"의 비용을 응답 크기 비율로 측정해 보기.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [chatty API](#chatty-api) | 요청이 너무 많고 작음 |
| extraneous fetching | 한 번에 너무 많이 가져옴 |
| [chunky API](#chunky-api) | 요청을 묶되 균형을 잡는 설계 |
| `SELECT *` | 전 열 조회. 이 안티패턴의 흔한 원인 |

## 더 읽을거리
- [Extraneous Fetching antipattern (Microsoft Learn)](https://learn.microsoft.com/en-us/azure/architecture/antipatterns/extraneous-fetching/) — 사례, 해법, 측정(직접 읽음).
