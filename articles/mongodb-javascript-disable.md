# 서버 측 JS 끄기 (noscripting)

> MongoDB 서버가 쿼리 안에서 **JavaScript를 실행하는 기능을 끄는 설정**(`security.javascriptEnabled: false` 또는 `--noscripting`). `$where` 같은 인젝션 통로를 원천 차단한다.

## 쉽게 말하면
식당 주방에서 손님이 "요리법을 직접 써서 주방에서 실행해 달라"는 요청을 받는 창구를 아예 막는 것이다. 평소 안 쓰는 창구라면 닫아 두는 편이 안전하다.

## 자세히
(MongoDB 설정 옵션 문서, 2026-12-16 확인.)
- `security.javascriptEnabled` 기본값은 **true**. false로 하면 서버 측 JavaScript 실행이 불가능해져 다음을 쓸 수 없다: `$where` 쿼리 연산자, `mapReduce` 명령, `$accumulator`, `$function`.
- 문서는 이 연산들을 쓰지 않으면 서버 측 스크립팅을 **끄라고 권고**한다. Map-reduce는 5.0부터 deprecated. 옵션은 `mongod`와 `mongos` 모두에 적용된다(이전 버전은 `mongod`만).
- 설정 예: `security:\n  javascriptEnabled: false`. 같은 효과의 명령행 플래그가 `--noscripting`(이전 버전 동작에 대한 일반 지식; 이번 확인 본문에는 플래그 언급이 잘렸음).
- 왜 중요한가: `$where` 같은 연산자에 사용자 입력이 문자열로 들어가면 **NoSQL 인젝션**으로 서버에서 임의 JS가 실행될 수 있다. 이 연산자가 필요 없으면 통로를 끄고, 쿼리는 일반 연산자(`$eq`, `$regex` 등)와 스키마 검증으로 만든다.
- 끄기 전: 애플리케이션이 위 기능을 쓰는지 먼저 확인한다.

## 그림으로 보기
```mermaid
flowchart LR
  U["사용자 입력"] --> Q["$where 쿼리 문자열"]
  Q --> J{"서버 JS 허용?"}
  J -->|"true"| X["JS 실행 → 인젝션 위험"]
  J -->|"false"| B["실행 거부"]
```

## 예시
```yaml
# /etc/mongod.conf
security:
  javascriptEnabled: false
```
- 스테이징에서 끈 뒤 앱 테스트를 돌려 `$where` 사용 여부를 확인하고 운영에 적용.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 서버 JS 끄기 | 실행 통로 차단 |
| 입력 검증 | 입력 값 걸러내기 |
| 파라미터화·스키마 | 쿼리 구조를 고정 |

## 더 읽을거리
- [MongoDB Self-Managed Configuration File Options](https://www.mongodb.com/docs/manual/reference/configuration-options/) — `security.javascriptEnabled`.
