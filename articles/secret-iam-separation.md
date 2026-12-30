# 접근·관리·감사 권한 분리

> 시크릿 저장소에서 **"값을 읽는 권한(앱)", "비밀을 만들고 관리하는 권한(관리자)", "누가 접근했는지 보는 권한(감사)"** 을 서로 다른 신원에 나눠 주어, 한 계정이 뚫려도 피해가 한정되게 하는 설계다.

## 쉽게 말하면
회사 금고에서 금고 안의 물건을 꺼내 쓰는 사람, 금고에 물건을 넣고 비밀번호를 바꾸는 담당자, 출입 기록부를 점검하는 감사 담당이 모두 같은 사람이면 위험하다. 역할을 나누고 각자 필요한 만큼만 열쇠를 주는 것이 권한 분리다.

## 자세히
(AWS Secrets Manager 문서 "Authentication and access control"과 "Secret encryption and decryption"을 직접 읽었다. 역할 나누기의 구체적 구성은 문서의 권고를 응용한 이 문서의 제안이며, 다른 클라우드의 IAM 이름은 다를 수 있다.)
- **정책 두 가지(AWS)**: 사람·역할에 붙는 **ID 기반 정책**과 비밀 자체에 붙는 **리소스 기반 정책**, 그리고 태그로 제어하는 ABAC가 있다. 계정 간 접근도 정책으로 연다.
- **관리자 권한과 일반 사용자의 분리(AWS 권고)**: 비밀 관리자에게는 `SecretsManagerReadWrite`와 `IAMFullAccess`가 필요하지만, 문서는 **최종 사용자에게 관리자 권한을 주지 말라**고 한다. 순환을 켜려면 IAMFullAccess가 필요한데 이것이 일반 사용자에게 맞지 않는 큰 권한이기 때문이다.
- **순환 함수의 권한**: Lambda 순환 함수는 해당 비밀과 대상 DB·서비스에 접근할 권한이 있어야 한다. 앱과 별도 역할로 둔다.
- **암호화 키 권한도 따로**: 비밀의 값을 만들거나 읽는 동작(`CreateSecret`, `GetSecretValue`, `PutSecretValue`, `UpdateSecret` 등)은 KMS 권한이 함께 필요하다. 키 정책에 `kms:ViaService` 조건을 걸면 키를 Secrets Manager를 통한 요청에만 쓰게 할 수 있다. 읽기 권한이 있어도 키 권한이 없으면 복호화가 안 된다.
- **감사**: 비밀 접근과 KMS 호출은 CloudTrail 등에 기록되고, 암호화 컨텍스트(`SecretARN`, `SecretVersionId`)로 어떤 비밀·버전인지 식별한다. 감사자는 로그를 읽는 권한만 갖고 값 읽기는 못 하게 한다(제안).
- **분리 구성 예(제안)**
  | 역할 | 할 수 있는 일 | 못 하는 일 |
  |---|---|---|
  | 앱 | 자기 비밀의 값 읽기 | 만들기·삭제·정책 변경 |
  | 비밀 관리자 | 만들기·교체 설정·삭제 | 앱 운영 데이터 접근 |
  | 순환 함수 | 해당 비밀 갱신·대상 서비스 접속 | 다른 비밀 접근 |
  | 감사자 | 로그·메타데이터 조회 | 값 읽기 |
- **최소 권한**: 앱은 필요한 비밀 하나의 읽기만 허용하는 정책부터 시작한다.

## 그림으로 보기
```mermaid
flowchart TD
  S["시크릿 저장소"]
  A["앱 역할<br/>값 읽기만"] --> S
  M["관리자 역할<br/>생성·교체·삭제"] --> S
  R["순환 함수 역할<br/>해당 비밀+대상 서비스"] --> S
  U["감사자 역할<br/>로그 조회"] -. 읽기 전용 .-> L["접근 로그"]
  S --> L
  K["암호화 키 권한"] --> S
```
```mermaid
flowchart LR
  X["앱 계정 탈취"] --> Y["읽을 수 있는 비밀만 노출"]
  Y --> Z["관리·삭제·다른 비밀은 안전"]
```

## 예시
- 챗봇 서버는 `prod/chatbot/openai-key` 하나만 읽는 역할을 쓴다. 키 교체는 보안 담당이 하고, 로그는 별도 감사 계정이 본다.
- 교육 활용: 역할 카드(앱·관리자·감사자)를 나눠 "누가 무엇을 할 수 있어야 하나"를 표에 채우는 활동.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 권한 분리 | 역할마다 다른 신원과 권한 |
| 최소 권한 | 한 역할에 필요한 만큼만 |
| [시크릿 버전](#secret-versions) | 값의 이력과 라벨 |
| [CMEK](#cmek) | 암호화 키를 고객이 관리 |

## 더 읽을거리
- [Authentication and access control for AWS Secrets Manager](https://docs.aws.amazon.com/secretsmanager/latest/userguide/auth-and-access.html) — 관리자·앱·순환·키 권한의 구분(직접 읽음).
- [Secret encryption and decryption in AWS Secrets Manager](https://docs.aws.amazon.com/secretsmanager/latest/userguide/security-encryption.html) — 키 권한, ViaService 조건, 암호화 컨텍스트(직접 읽음).
