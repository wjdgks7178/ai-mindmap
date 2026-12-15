# Providers 인터페이스

> **Providers**는 인증·커넥터·텔레메트리·기능 플래그 같은 **횡단 관심사(여러 영역에 걸치는 공통 기능)를 한 군데의 명시적 인터페이스로만 도메인에 들어오게 하는** 설계다. 다른 경로로 접근하면 기계적으로 막는다.

## 쉽게 말하면
건물에 전기·수도·인터넷이 여기저기 마구 연결되어 있으면 고장 때마다 벽을 다 뜯어야 한다. 모든 설비를 **한 개의 설비 입구**로만 들어오게 하면 어디를 보면 되는지 분명해진다.

## 자세히
(OpenAI "Harness engineering: leveraging Codex in an agent-first world" 확인)
- **배경**: 이 글에서 각 업무 도메인은 `Types → Config → Repo → Service → Runtime → UI` 층으로 나뉘고, 코드는 정해진 앞쪽 방향으로만 의존할 수 있다. → [계층 아키텍처 불변식](#layered-architecture-invariant)
- **Providers**: 인증, 커넥터, 텔레메트리, 기능 플래그 같은 **횡단 관심사**는 도메인에 **Providers라는 단일 인터페이스**로만 들어온다. 도메인 밖의 Utils 모듈이 Providers로 공급되는 구조가 그림에 있다. **그 밖의 횡단 접근은 허용되지 않으며 기계적으로 강제**된다.
- **강제 수단**: 커스텀 린터(글은 Codex가 생성했다고 함)와 구조 테스트. 글은 이를 "경계는 중앙에서 강제하되 경계 안의 국소 자율은 허용"하는 방식이라 설명한다. → [구조 테스트](#structural-tests)
- **에이전트에게 좋은 이유**(해석): 에이전트가 코드를 마음대로 만들 때도 "인증은 어디서 오는가"의 답이 하나라서 **일관된 패턴을 복제**하기 쉽고, 위반은 린터가 즉시 알려 준다.
- 한계: 글은 설계 철학을 소개하는 것이지 구현 코드를 공개한 것이 아니다. 우리 프로젝트에 적용하려면 작은 모듈 하나(예: `providers/`)에서 시작해 의존 방향 검사를 붙여 본다(일반 지식).

## 그림으로 보기
```mermaid
flowchart LR
  U["Utils (도메인 밖)"] --> P["Providers: 인증·커넥터·텔레메트리·플래그"]
  P --> D["도메인: Types→Config→Repo→Service→Runtime→UI"]
  X["다른 경로의 횡단 접근"] -.->|"금지: 린터가 차단"| D
```
```mermaid
flowchart TD
  A["서비스 코드가 인증이 필요"] --> B["Providers의 인증 인터페이스 호출"]
  B --> C["한 곳만 고치면 전체 동작 변경"]
```

## 예시
```ts
// providers/index.ts : 도메인이 쓸 수 있는 유일한 횡단 입구
export interface Providers {
  auth: AuthProvider;
  telemetry: Telemetry;
  flags: FeatureFlags;
}
// 도메인 코드는 process.env나 외부 SDK를 직접 import하지 않고 providers만 받는다.
```
- 린터 규칙 예: "`domain/**`에서 `@sentry/*`를 직접 import 금지. providers.telemetry를 쓸 것."

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| Providers | 횡단 기능의 **단일 입구** |
| 의존성 주입 | 구현을 바깥에서 넣는 일반 기법(Providers가 쓸 수 있는 방법) |
| 유틸 함수 모음 | 아무 데서나 import, 경계 없음 |
| [계층 아키텍처 불변식](#layered-architecture-invariant) | 방향 규칙 |

## 더 읽을거리
- [Harness engineering (OpenAI)](https://openai.com/index/harness-engineering/) — 계층·Providers·린터 강제.
