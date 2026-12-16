# 정책 결정과 집행 분리

> 접근 제어에서 **"허용할지 판단(PDP, Policy Decision Point)"과 "그 결정을 실제로 적용(PEP, Policy Enforcement Point)"을 서로 다른 부품**으로 나누는 구조. 정책은 한 곳에서 관리하고 앱은 결정을 따르기만 한다.

## 쉽게 말하면
공항 보안에서 "이 승객을 통과시킬지"를 정하는 규정·심사관(결정)과, 게이트에서 실제로 문을 열고 닫는 직원(집행)은 다른 역할이다. 규정이 바뀌어도 게이트 직원을 다시 교육하지 않고 심사 규정 한 곳만 고치면 된다.

## 자세히
**NIST SP 800-162** *Guide to ABAC Definition and Considerations*(PDF 원문 확인)와 **XACML**(위키백과 요약):
- **ABAC(속성 기반 접근 제어, NIST 정의)**: 주체의 속성, 객체의 속성, 환경 조건, 그리고 그 속성·조건으로 쓴 정책 집합에 따라 요청을 허용·거부.
- **PDP**: "적용 가능한 정책을 평가해 접근 결정을 계산"하며 정책 충돌을 조정한다. **PEP**: "주체가 보호된 객체에 접근하려는 요청에 대해 PDP가 낸 결정을 **집행**"한다. NIST는 PDP·PEP 기능이 분산 또는 중앙 집중일 수 있고 물리적·논리적으로 분리될 수 있다고 하며, 기업이 **중앙 결정 서비스**를 두고 PEP에 결정을 전달하는 예를 든다. 중앙 관리의 이점.
- **XACML 흐름(위키백과)**: ① PEP가 사용자 요청을 가로채 인가 요청으로 변환 ② PDP로 전달 ③ PDP가 PRP(정책 저장소)의 정책을 평가, 필요 시 **PIP**에서 속성 값을 가져옴(정책은 **PAP**가 관리) ④ 결정 반환: Permit / Deny / NotApplicable / Indeterminate ⑤ PEP가 결정을 집행.
- **장점**: PDP는 환경에 독립적이어서 하나의 결정점이 여러 환경에 쓰일 수 있고, 정책을 한곳에 두면 일관성이 높아진다(위키백과의 서술).
- **웹앱·바이브코딩에 적용(제안)**: 권한 규칙이 컨트롤러마다 `if user.role == ...`로 흩어지면 빠뜨리기 쉽다. 정책 엔진(예: OPA, Cedar 같은 정책 도구)에 결정을 맡기고 앱은 `allow(user, action, resource)` 호출 결과만 집행하게 한다. 주의: 집행 지점이 빠지면 결정이 무의미하므로 모든 진입로(API·배치·관리 화면)에서 집행을 확인.
- 한계: 분리하면 구성요소·지연이 늘고 정책 오류의 영향도 커진다. 기본값은 "거부(deny by default)".

## 그림으로 보기
```mermaid
sequenceDiagram
  participant U as 사용자
  participant E as PEP 앱·게이트웨이
  participant D as PDP 정책 엔진
  participant I as PIP 속성 저장소
  U->>E: 요청
  E->>D: 인가 요청
  D->>I: 속성 조회
  D-->>E: Permit 또는 Deny
  E-->>U: 집행 결과
```
```mermaid
flowchart LR
  P["정책 변경"] --> PDP["PDP 한 곳만 수정"]
  PDP --> PEP["여러 PEP가 따름"]
```

## 예시
- 문서 앱: "작성자 본인 또는 같은 팀 관리자만 삭제 가능"을 정책 엔진에 두고, 삭제 API는 `allow()`가 false면 403.
- 교육 활용: 공항 보안 비유로 결정/집행 구분.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| PDP | 결정을 계산 |
| PEP | 결정을 집행 |
| PIP·PAP | 속성 제공·정책 관리 |
| [ABAC](#abac) | 속성에 기반한 접근 제어 방식 |

## 더 읽을거리
- [NIST SP 800-162: Guide to ABAC](https://nvlpubs.nist.gov/nistpubs/specialpublications/nist.sp.800-162.pdf) — ABAC 정의, PDP·PEP.
- [XACML (Wikipedia)](https://en.wikipedia.org/wiki/XACML) — 결정·집행 요청 흐름.
