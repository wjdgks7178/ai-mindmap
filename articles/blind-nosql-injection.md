# 블라인드·타이밍 NoSQL 주입

> 오류 메시지나 데이터가 화면에 직접 나오지 않아도, **응답이 달라지거나 지연되는 정도**를 단서로 값을 한 글자씩 추정하는 NoSQL 주입 공격. 방어는 입력 검증·매개변수화·서버 측 JS 비활성화다.

## 쉽게 말하면
금고 안은 못 보더라도 "첫 글자가 a냐고 물으면 문이 **1초 늦게** 열린다"처럼 반응 차이를 관찰하면 비밀번호를 한 글자씩 맞힐 수 있다. 답이 직접 보이지 않아도 **반응의 차이**가 정보가 된다.

## 자세히
(PortSwigger *NoSQL injection*, MongoDB `$where` 문서 — 직접 읽음. 이해와 방어 목적)
- **블라인드의 뜻**: 오류가 응답을 바꾸지 않는 상황에서도 **응답 내용의 차이(참/거짓)**나 **시간 지연**으로 조건의 참거짓을 알아낸다.
- **참/거짓 오라클**: 문서는 `$where`의 JavaScript 구문 주입에서 `this.password[0] == 'a'` 같은 조건이 참일 때와 거짓일 때 응답이 다름을 이용해 값을 추정할 수 있다고 설명한다. 연산자 주입에서는 `$regex`(예: 앞부분이 `^a.*`와 일치)로 같은 일을 할 수 있다. 필드 이름도 같은 식으로 알아낼 수 있다.
- **타이밍 변형**: 응답이 같더라도 조건이 참일 때만 `sleep(5000)`처럼 **5초 지연**이 생기게 하는 식을 넣고, 먼저 기준 응답 시간을 잰 뒤 비교한다. (`$where` 문서가 `sleep()`이 $where에서 쓸 수 있는 함수 목록에 있음을 보여 준다.)
- **왜 위험한가**: 한 번에 한 비트(참/거짓)씩만 새지만 자동화하면 비밀번호·토큰 같은 짧은 비밀은 금방 복원된다.
- **방어(문서·MongoDB 권고)**
  1. 입력을 **허용 문자 화이트리스트**로 검증하고 키도 허용 목록만 통과 → [연산자 주입](#operator-injection)
  2. 쿼리에 입력을 이어 붙이지 말고 **매개변수화**
  3. 서버 측 JS를 쓰지 않으면 `security.javascriptEnabled=false`/`--noscripting`으로 **비활성화**(`$where`·`$function`·`$accumulator`·`mapReduce` 중단) → [`$expr`로 대체](#mongodb-expr-operator)
  4. (해석) 로그인·조회 API에 **요청 속도 제한**과 이상 응답시간 모니터링을 둬 자동화된 추측을 늦춘다.

## 그림으로 보기
```mermaid
flowchart LR
    A["참/거짓 조건을 입력에 삽입"] --> B["서버 응답/지연 관찰"] --> C["한 글자 확정"] --> D["다음 글자 반복"]
```
```mermaid
flowchart TD
    D["방어"] --> V["입력 화이트리스트·타입 검증"]
    D --> P["매개변수화"]
    D --> J["서버 측 JS 비활성화"]
    D --> R["속도 제한·이상 징후 탐지"]
```

## 예시
- 점검 질문(리뷰 체크리스트): ① 로그인·검색 API가 요청 본문을 쿼리에 그대로 넣는가 ② `$where`·`mapReduce`를 쓰는가 ③ 응답 시간이 입력에 따라 크게 달라지는 경로가 있는가.
- AI가 생성한 검색 API를 리뷰할 때 "필터 객체를 `req.query` 그대로 `find()`에 넘기는 코드"를 가장 먼저 찾는다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [블라인드 SQL 주입](#blind-sql-injection) | 같은 개념의 SQL 버전 |
| [연산자 주입](#operator-injection) | 직접 인증 우회·추출 |
| 오류 기반 주입 | 오류 메시지에서 정보 획득 |
| [MongoDB $where](#mongodb-where-operator) | 구문 주입의 통로가 되는 연산자 |

## 더 읽을거리
- [NoSQL injection (PortSwigger)](https://portswigger.net/web-security/nosql-injection) — 블라인드·타이밍·예방(직접 읽음).
- [$where (MongoDB Docs)](https://www.mongodb.com/docs/manual/reference/operator/query/where/) — JS 비활성화 권고(직접 읽음).
