# Mongoose sanitizeFilter

> Mongoose의 전역 옵션으로, 쿼리 필터 안에 들어온 **`$`로 시작하는 연산자 객체를 `$eq`로 감싸 "그냥 값"으로 취급**하게 만든다. 사용자가 `{ "$ne": null }` 같은 객체를 보내 로그인을 우회하는 NoSQL 인젝션을 막는 장치다.

## 쉽게 말하면
도서관 검색창에 책 제목을 적으라고 했는데 누가 "제목이 비어 있지 않은 모든 책"이라는 **명령**을 적어 낸다. sanitizeFilter는 그 쪽지를 "이 글자 그대로의 제목"이라고 도장을 찍어 버려서 명령으로 해석되지 않게 한다.

## 자세히
(Mongoose API 문서의 `sanitizeFilter` 항목을 2026-12-13에 읽었다. 문서는 이 옵션이 도입된 버전을 적지 않는다. 공격 개념은 [NoSQL 인젝션](#nosql-injection)에 있다.)
- **문제 상황(일반 원칙)**: 서버가 `User.findOne({ username: req.body.username, pwd: req.body.pwd })`처럼 요청 본문을 그대로 필터에 넣을 때, 공격자가 JSON으로 `pwd: { "$ne": null }`을 보내면 "비밀번호가 null이 아닌 사용자"로 해석되어 비밀번호 없이 통과할 수 있다.
- **동작(문서)**: 필터의 중첩 객체 중 **`$`로 시작하는 속성이 있으면 `$eq`로 감싼다.**
  ```js
  const obj = { username: 'val', pwd: { $ne: null } };
  sanitizeFilter(obj);
  // { username: 'val', pwd: { $eq: { $ne: null } } }
  ```
  결과적으로 `pwd`가 "객체 `{ $ne: null }`와 같은 값"을 찾는 조건이 되어 연산자로 작동하지 않는다.
- **켜는 법(문서)**: `mongoose.set('sanitizeFilter', true)`. **기본값은 `false`**이므로 켜지 않으면 보호되지 않는다.
- **예외(문서)**: 개발자가 의도한 연산자는 `mongoose.trusted()`로 감싸 건너뛴다. 예: `pwd: trusted({ $type: 'string', $eq: 'my secret' })`는 그대로 유지된다.
- **한계(해석)**: 이 옵션은 필터를 방어할 뿐이다. 근본적으로는 [Zod 같은 스키마 검증](#zod-input-validation)으로 입력이 문자열인지 먼저 확인하는 것이 좋다(타입이 문자열이 아니면 거부). 이 둘은 겹쳐 쓰는 다중 방어다. `$where` 같은 서버 측 JavaScript 실행 연산자는 별도 위험이 있다([`$where`](#mongodb-where-operator)).
- **참고**: `strictQuery`(기본 `false`, 값은 `true`·`false`·`'throw'`)는 스키마에 없는 필드를 쿼리에서 어떻게 다룰지에 관한 별도 옵션이다. 세부 동작은 Mongoose Schemas 가이드를 확인한다.

## 그림으로 보기
```mermaid
flowchart LR
  A["req.body<br/>pwd: {$ne: null}"] --> B["sanitizeFilter"]
  B --> C["pwd: {$eq: {$ne: null}}"]
  C --> D["연산자가 아닌 값으로 비교<br/>불일치 → 로그인 실패"]
```
```mermaid
flowchart TD
  I["입력"] --> V["1차: 스키마 검증<br/>문자열만 허용"]
  V --> S["2차: sanitizeFilter"]
  S --> Q["쿼리 실행"]
```

## 예시
```js
mongoose.set('sanitizeFilter', true);   // 앱 시작 시 한 번

const user = await User.findOne({
  username: req.body.username,
  pwd: req.body.pwd,        // { $ne: null }이 와도 연산자로 작동하지 않음
});
```
- AI가 만든 로그인 코드를 점검할 때 "Mongoose 전역에서 sanitizeFilter가 켜져 있나?"를 체크리스트에 넣는다.
- 교육 소재: 같은 로그인 요청을 옵션 끄고/켜고 보내 결과 비교(테스트 환경에서만).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [NoSQL 인젝션](#nosql-injection) | 공격 자체. sanitizeFilter는 방어 옵션 |
| [Mongoose 스키마 검증](#mongoose-schema-validation) | 저장 시 데이터 규칙. 쿼리 필터 방어와는 층이 다름 |
| [Zod로 입력 검증](#zod-input-validation) | 요청 단계에서 타입을 강제. sanitizeFilter 앞단 방어 |
| [SQL 인젝션](#sql-injection) | 같은 계열이지만 연산자 객체가 아닌 문자열 결합이 원인 |

## 더 읽을거리
- [Mongoose API: sanitizeFilter](https://mongoosejs.com/docs/api/mongoose.html) — 동작·옵션·trusted(직접 읽음).
