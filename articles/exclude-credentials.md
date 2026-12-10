# excludeCredentials

> 패스키 등록 시 **이미 계정에 연결된 크리덴셜 ID 목록을 넘겨, 같은 인증기에 중복 패스키가 만들어지지 않게** 하는 `navigator.credentials.create()` 옵션.

## 쉽게 말하면
이미 회원증이 있는 사람에게 같은 회원증을 또 발급하지 않도록 기존 번호 목록을 접수 창구에 주는 것이다.

## 자세히
(passkeys.dev 부트스트래핑 문서 직접 확인.)
- `excludeCredentials`는 계정에 연결된 패스키의 크리덴셜 ID를 나열해 **이미 패스키가 있는 인증기에 중복 생성**을 막는다.
- 같은 문서: 비패스키 방식(비밀번호·SMS)으로 로그인한 직후, 새 계정을 만든 직후, 다른 기기의 패스키로 로그인한 경우에는 **패스키 설정을 제안**하는 것이 좋다.
- 비패스키 경로: 사용자명 입력 후 다음 화면에서 비밀번호나 SMS 같은 추가 챌린지를 통과해 로그인.
- 복구가 가장 약한 고리가 될 수 있다는 점은 이 문서에서 직접 다루지 않았다([복구 설계](#passkey-recovery-design)).

## 그림으로 보기
```mermaid
sequenceDiagram
  participant S as 서버
  participant B as 브라우저
  S->>B: create 옵션 + excludeCredentials
  B->>B: 이미 있는 인증기는 제외
  B-->>S: 새 패스키 (중복 없음)
```

## 예시
"이 기기에는 이미 패스키가 있습니다" 안내를 띄워 중복 등록을 막는다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| excludeCredentials | 등록 중복 방지 |
| allowCredentials | 로그인 때 허용 목록 |

## 더 읽을거리
- [passkeys.dev: Bootstrapping](https://passkeys.dev/docs/use-cases/bootstrapping/) — 직접 읽음.
