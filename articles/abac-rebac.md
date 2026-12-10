# ABAC와 ReBAC

> OWASP는 애플리케이션 개발에서 **ABAC(속성 기반)와 ReBAC(관계 기반)를 일반적으로 선호**한다. RBAC(역할 기반)는 객체 수준 결정과 멀티테넌트에서 한계가 있다.

## 쉽게 말하면
RBAC는 "직원이면 입장", ABAC는 "직원이고 근무 시간이며 회사 기기면 입장", ReBAC는 "이 글을 쓴 사람이면 수정 가능"처럼 관계로 정한다.

## 자세히
(OWASP 인가 치트시트 직접 확인.)
- **RBAC**: 역할만으로 접근 허용. 객체 단위 결정, 다중 조건, 멀티테넌트 사용에 어려움.
- **ABAC**: 시간·기기 같은 **속성**으로 결정.
- **ReBAC**: 사용자와 리소스 사이의 **관계**(예: 글 작성자)로 결정.
- 정책 관리와 집행을 분리하면 ABAC를 업데이트하기 쉽다(문서). 정책 결정 지점이라는 이름은 이 페이지에 없다.
- AI 앱에서는 "이 사용자가 이 문서를 볼 수 있는가"를 ReBAC로, "업무 시간·사내 네트워크 조건"을 ABAC로 표현하는 식으로 조합한다(일반 응용).

## 그림으로 보기
```mermaid
flowchart LR
  R["RBAC: 역할"] --> D["허용 판단"]
  A["ABAC: 속성"] --> D
  B["ReBAC: 관계"] --> D
```

## 예시
문서 공유 서비스: 소유자·편집자 관계(ReBAC) + 조직·기기 조건(ABAC).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| RBAC | 역할 단위, 단순 |
| ABAC | 속성 조건 |
| ReBAC | 관계 그래프 |

## 더 읽을거리
- [OWASP Cheat Sheet: Authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) — 직접 읽음.
