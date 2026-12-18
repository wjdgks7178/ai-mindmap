# 새 컨텍스트 리뷰

> 코드를 **쓴 대화를 보지 못한 별도의 에이전트(새 서브에이전트·새 세션)**가 diff만 보고 검토하게 하는 방식. 작성자의 변명·가정·"이건 의도한 거야"라는 맥락이 리뷰어에게 새어 들어가지 않아 더 냉정한 눈으로 본다.

## 쉽게 말하면
**글을 쓴 사람이 직접 교정**하면 오타가 안 보인다. 머릿속에 "이렇게 써야 하는 글"이 이미 있기 때문이다. 처음 읽는 동료에게 맡기면 걸리는 곳이 달라진다. AI도 자기가 쓴 코드를 같은 대화 안에서 리뷰하면 자기 논리에 동의하기 쉽다.

## 자세히
(Claude Code 문서 *Best practices*, 직접 읽음)
- **도구**: 터미널의 `/code-review`는 **대화를 보지 못한 새 서브에이전트**가 diff를 검토한다. 문서는 "코드를 쓰지 않은 쪽"의 검토를 완료 확인의 가장 강한 단계(프롬프트 지시 → `/goal` → Stop 훅 → 새 에이전트 리뷰)로 놓는다.
- **명세에 맞춰 검토**: 일반 버그 사냥 대신 계획 대비 검토를 하려면 프롬프트를 직접 쓴다. 예(문서): "서브에이전트로 rate limiter diff를 `SPEC.md`와 대조해 모든 요구가 구현됐고 열거된 엣지 케이스에 테스트가 있는지 확인, 정확성에 영향 주는 빈틈만 보고하고 스타일은 건너뛰어라". 세션 시작 때 `SPEC.md`로 새 세션에서 구현하라는 권고도 같은 맥락 — **깨끗한 컨텍스트와 문서화된 "완료의 정의"**.
- **왜 효과가 있나(해석)**: 같은 모델이라도 작성 과정의 긴 맥락이 없으면 사후 합리화에 덜 끌린다. 한편 자기 출력을 더 좋게 평가하는 자기 선호 편향이 알려져 있어([자기 선호 편향](#self-preference-bias)) 다른 모델·다른 컨텍스트가 도움이 된다.
- **한계**: 리뷰어도 모델이라 틀릴 수 있고, 작성 의도를 모르므로 정당한 설계를 문제로 볼 수 있다. 위임 프롬프트에 필요한 배경만 적고([위임 프롬프트 맥락](#delegation-prompt-context)), 결과는 사람이 판단한다.

## 그림으로 보기
```mermaid
flowchart LR
    A["작성 에이전트<br/>긴 대화·가정 보유"] --> D["diff + SPEC.md"]
    D --> R["리뷰 에이전트<br/>대화 없음"]
    R --> F["빈틈 보고서"]
    F --> H["사람 판단"]
```
```mermaid
flowchart TD
    S["같은 컨텍스트 리뷰"] --> S1["작성 논리에 동의하기 쉬움"]
    N["새 컨텍스트 리뷰"] --> N1["diff와 명세만으로 판단"]
```

## 예시
```text
use a subagent to review the rate limiter diff against SPEC.md,
check every requirement is implemented and the listed edge cases have tests,
report gaps that affect correctness and skip style
```
리뷰어가 "요구 4번(429 응답 헤더) 구현이 없고 테스트도 없음"이라고 보고하면, 작성자 에이전트가 그 항목만 고친다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [컨텍스트 오염](#context-pollution) | 관련 없는 정보가 쌓여 판단이 흐려지는 문제. 이 방식은 그 해법의 하나 |
| [AI 보조 리뷰](#ai-assisted-review) | AI가 PR을 먼저 훑는 일반 개념. 새 컨텍스트는 그 중 "작성 과정을 모르는" 설계 |
| [파일로 넘기는 인수인계](#file-based-handoff) | 에이전트 간 정보를 파일로만 전달 — 새 컨텍스트 리뷰의 입력 방식 |

## 더 읽을거리
- [Best practices for Claude Code](https://code.claude.com/docs/en/best-practices) — "Give Claude a check to run": `/code-review`, 명세 대조 리뷰 프롬프트(직접 읽음).
