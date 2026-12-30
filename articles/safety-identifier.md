# safety_identifier

> OpenAI API 요청에 붙이는 **사용자별 안정적 식별자**(해시한 문자열). 서비스 사용자 중 한 명이 정책을 어겼을 때 OpenAI가 **그 사용자만 특정해 조치**하게 하고, 서비스 전체의 모델 접근이 제한되는 일을 줄인다.

## 쉽게 말하면
호텔 투숙객 중 한 명이 문제를 일으켰을 때 객실 번호를 알면 그 방만 조치할 수 있다. 방 번호가 없으면 호텔 전체가 영업 정지를 당할 수도 있다. `safety_identifier`는 사용자의 "객실 번호" 같은 역할이다.

## 자세히
(OpenAI 개발자 문서의 "Safety best practices"를 직접 읽었다. 문서는 변경될 수 있어 사용 전 최신 내용을 확인한다.)
- **정의(문서)**: 개별 사용자가 모델과 상호작용하는 제품에 권하는 선택 파라미터. "OpenAI가 오용을 감지하고 정책 위반에 대해 팀에 구체적 피드백을 주는 데 도움이 되는 안정적 식별자"다.
- **해시(문서)**: 사용자별로 고유한 문자열을 쓰고, 개인정보를 보내지 않도록 **사용자 이름이나 이메일을 해시**하라고 권한다. 로그인하지 않은 미리보기에서는 세션 ID를 쓸 수 있다.
- **효과(문서)**: 식별자가 없으면 OpenAI가 위반한 사용자만으로 제한하기 어려워, 반복되는 정책 위반이 **조직 전체의 모델 접근 제한**으로 이어질 수 있다. 식별자가 있으면 플래그된 요청을 특정 발신자에게 추적해 조치를 그 사용자에게 한정할 수 있다.
- **사용법(문서)**: API 요청에 `safety_identifier`로 전달한다. Images API와 Realtime API에는 별도 규칙이 있고, 식별자는 API나 세션이 달라지면 이어지지 않는다.
- **개인정보 관점(해석)**: 이메일 원문 대신 **솔트를 넣은 해시**를 쓰면 외부 서비스에 개인정보를 보내지 않으면서 같은 사용자를 일관되게 식별한다. 단 해시가 바뀌면(솔트·방식 변경) 이력이 끊긴다.
- **함께 쓰는 것(문서)**: 무료 Moderation API, 사람 검토(HITL), 적대적 시험, 프롬프트 설계, 로그인·결제 등 사용자 확인(KYC).

## 그림으로 보기
```mermaid
flowchart LR
  U["서비스 사용자 A·B·C"] --> S["내 서버<br/>사용자별 해시 ID 생성"]
  S --> API["OpenAI API<br/>safety_identifier=해시"]
  API --> F["정책 위반 감지"]
  F --> T["해당 해시의 사용자에게만 조치"]
```
```mermaid
flowchart TD
  N["식별자 없음"] --> O["조직 전체 접근 제한 위험"]
  Y["식별자 있음"] --> P["위반 사용자만 특정"]
```

## 예시
```python
import hashlib
sid = hashlib.sha256(("salt-" + user_email).encode()).hexdigest()
client.responses.create(model="...", input="...", safety_identifier=sid)
```
- 위는 형식 예이며 솔트 관리와 파라미터 이름은 최신 문서에서 확인한다.
- 교육 활용: "한 명의 문제가 우리 서비스 전체를 막는 일을 어떻게 피할까?" 사례 토론.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| safety_identifier | 사용자 단위 오용 추적용 식별자 |
| 세션 ID | 비로그인 상황의 대체 식별자 |
| API 키 | 조직·프로젝트 단위 인증 |
| [Moderation API](#moderation-api) | 콘텐츠 위험을 점수화하는 별개 도구 |

## 더 읽을거리
- [OpenAI — Safety best practices](https://developers.openai.com/api/docs/guides/safety-best-practices) — safety_identifier, HITL, 적대적 시험, KYC(직접 읽음).
