# 신원에서 객체 도출

> 객체(레코드)를 찾을 때 **클라이언트가 보낸 ID를 믿지 말고, 로그인한 사용자의 신원(세션)에서 "내 것"의 범위를 먼저 정한 뒤** 그 안에서 찾는 방식. ID 노출 자체를 줄여 IDOR를 막는다.

## 쉽게 말하면
도서관에서 "대출 번호 123번 책 반납"이라고 말하면 남의 대출도 건드릴 수 있다. 대신 "내 대출 목록 중에서 이 책 반납"이라고 하면, 내 목록에 없는 건 아예 찾을 수 없다. 검색의 출발점을 "나"로 두는 것이다.

## 자세히
OWASP *Insecure Direct Object Reference Prevention Cheat Sheet*(열람 2026-12):
- **IDOR**: 공격자가 URL·매개변수의 식별자를 바꿔 객체에 접근·수정하는 취약점. 구성 3요소: 객체, 그에 대한 참조, **빠진 객체 수준 권한 검사**.
- **완화(문서)**: ① **객체마다 권한 검사**, 조회를 **현재 사용자 범위로 제한**(모든 레코드가 아니라 사용자 본인의 프로젝트에서만 검색) ② 가능하면 **식별자를 URL·POST 본문에 노출하지 않기**, 현재 사용자는 **세션 정보로 판단**하고 다단계 흐름에서는 식별자를 세션에 실어 전달 ③ UUID 같은 **무작위·추측 어려운 식별자는 심층 방어**(식별자를 암호화하는 것은 안전하게 하기 어려워 권하지 않음).
- **난독화로 충분하지 않은 이유**: 복잡한 ID는 추측을 어렵게 하지만, 공격자가 권한 없는 객체의 URL을 얻으면 앱이 그래도 막아야 한다. 접근 제어가 필수.
- **테스트(문서)**: 서로 다른 권한 범위의 **계정 2개 이상**을 만들고 각자 객체를 소유하게 한 뒤, 한 계정으로 상대 객체를 참조를 바꿔 접근해 **읽기·생성·수정·삭제·내보내기·관리 작업**이 모두 거부되는지 확인.
- **구현 형태(제안)**: `GET /me/projects` 또는 `GET /projects`(서버가 세션 사용자로 필터)처럼 사용자 범위를 경로·쿼리에서 빼고 서버가 도출. 서버 코드에서 `current_user.projects.find(id)`처럼 **소유 관계를 통해 조회**하면 소유자 아닌 id는 "없음"으로 처리.
- 한계: 공유·협업 기능(남의 객체를 볼 수 있는 경우)은 단순 소유 관계로는 부족해 정책 기반 권한이 필요([정책 결정과 집행 분리](#policy-decision-point)).

## 그림으로 보기
```mermaid
flowchart LR
  S["세션: 로그인한 사용자"] --> Sc["내 프로젝트 범위"]
  Sc --> F["그 안에서 id로 조회"]
  F -->|"범위 밖 id"| NF["없음/403"]
```
```mermaid
flowchart TD
  A["클라이언트 owner_id 신뢰"] --> B["IDOR 위험"]
  C["세션에서 도출"] --> D["안전"]
```

## 예시
```python
project = current_user.projects.get(id=project_id)   # 소유 관계로 조회
```
- 바이브코딩: AI가 만든 API가 `owner_id`를 요청 본문에서 받는지 확인하고 세션에서 가져오도록 수정.
- 교육 활용: 두 계정 테스트 시나리오 작성.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 신원에서 객체 도출 | 조회 범위를 세션 사용자로 한정 |
| [소유권 검사](#ownership-check) | 조회 후 소유자 확인 |
| IDOR/BOLA | 막으려는 취약점 |
| 난독화 ID | 추측 어렵게(보조 수단) |

## 더 읽을거리
- [OWASP IDOR Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Insecure_Direct_Object_Reference_Prevention_Cheat_Sheet.html) — 완화·테스트.
- [OWASP API1:2023 BOLA](https://api-security.owasp.org/editions/2023/en/0xa1-broken-object-level-authorization) — API 관점.
