# 연산자 주입 ($ne·$regex)

> NoSQL(특히 MongoDB) 쿼리에서 **입력값 자리에 문자열 대신 "쿼리 연산자 객체"를 끼워 넣어** 조건의 의미를 바꾸는 공격. 로그인 검사가 "비밀번호 = 입력값"에서 "비밀번호 ≠ 아무 값"으로 변질돼 인증이 우회될 수 있다. 바이브코딩으로 생성한 로그인 코드가 특히 점검할 대상이다.

## 쉽게 말하면
문서 접수대에서 "이름이 ___인 사람"이라고 적게 한 칸에, 누군가 이름 대신 **"홍길동이 아닌 모든 사람"**이라는 규칙을 적어 넣는 것과 같다. 접수대가 칸의 내용을 문자열이 아니라 규칙으로 해석하면 엉뚱한 사람이 걸려 나온다.

## 자세히
(PortSwigger Web Security Academy *NoSQL injection*, 직접 읽음)
- **두 유형**: ① 구문 주입(쿼리 구문을 깨고 로직 삽입, SQL 주입과 유사) ② **연산자 주입**(입력에 `$ne` 같은 쿼리 연산자를 삽입). 영향은 인증 우회, 데이터 추출·수정, 서비스 거부, 서버 측 코드 실행까지.
- **MongoDB 연산자**: `$ne`(같지 않음), `$in`(배열 중 하나), `$regex`(정규식 일치), `$where`(JavaScript 식).
- **원리**: JSON 본문이나 URL 파라미터를 서버가 **객체로 파싱해 그대로 쿼리에 넣으면**, 문자열이어야 할 `username`·`password` 자리에 `{"$ne": ...}` 같은 객체가 들어갈 수 있다. 문서가 보이는 예: JSON 로그인에서 두 필드에 `$ne`를 넣으면 컬렉션의 **첫 사용자로 로그인**되고, `$in`으로 특정 계정 목록을 겨냥하기도 한다. URL 파라미터에서는 `username=wiener`가 `username[$ne]=invalid` 형태로 해석될 수 있고, 안 되면 `Content-Type: application/json`의 JSON 본문으로 바꿔 시도한다.
- **`$regex` 악용**: `{"password": {"$regex": "^a.*"}}`처럼 앞글자가 맞는지 응답 차이로 확인하며 한 글자씩 알아내는 데이터 추출이 가능 → [블라인드·타이밍 NoSQL 주입](#blind-nosql-injection).
- **방어(문서의 예방 항목)**: ① 허용 문자 **화이트리스트**로 입력 검증 ② 입력을 쿼리에 이어 붙이지 말고 **매개변수화** ③ **허용된 키만 통과**시키는 화이트리스트로 연산자 키 차단 ④ 해당 DB의 보안 문서 준수.
- **AI 코딩 맥락(해석)**: AI가 만든 Express+Mongoose 로그인 코드가 `User.findOne({ email: req.body.email, password: req.body.password })`처럼 본문을 그대로 쓰는지 리뷰한다. 입력 타입을 문자열로 강제하고(스키마 검증), 비밀번호는 평문 비교가 아니라 해시 비교를 한다.

## 그림으로 보기
```mermaid
flowchart LR
    I["입력: 문자열 기대"] --> P["서버가 JSON을 객체로 파싱"] --> Q["쿼리에 그대로 삽입"] --> X["객체가 연산자로 해석됨 → 조건 의미 변질"]
```
```mermaid
flowchart TD
    D["방어"] --> D1["타입 검증: 문자열만 허용"]
    D --> D2["연산자 키($로 시작) 차단"]
    D --> D3["매개변수화·ODM 스키마"]
    D --> D4["비밀번호는 해시 비교"]
```

## 예시
- 안전한 코드(개념, Node):
  ```js
  const email = String(req.body.email);          // 객체가 오면 문자열로 강제
  if (typeof req.body.password !== "string") return res.sendStatus(400);
  const user = await User.findOne({ email });    // 비밀번호는 쿼리에 넣지 않고
  const ok = user && await bcrypt.compare(req.body.password, user.passwordHash);
  ```
- 리뷰 체크: "요청 본문 필드가 쿼리에 **타입 검증 없이** 들어가는가?"

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [SQL 인젝션](#sql-injection) | 구문 조작. 연산자 주입은 객체 구조 조작 |
| [NoSQL 인젝션](#nosql-injection) | 상위 개념(구문+연산자) |
| [블라인드 NoSQL 주입](#blind-nosql-injection) | 응답·지연 차이로 값 추정 |
| [프롬프트 인젝션](#prompt-injection) | LLM에 대한 지시 주입. 이름만 비슷한 별개 문제 |

## 더 읽을거리
- [NoSQL injection (PortSwigger Web Security Academy)](https://portswigger.net/web-security/nosql-injection) — 유형·연산자·예방(직접 읽음).
