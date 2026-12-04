# 미실행 명시

> 완료 보고에 **"실행한 검사"만이 아니라 "실행하지 못했거나 없었던 검사"도 이유와 함께 적게** 하는 규칙이다. 일부만 확인하고 전체가 성공한 것처럼 말하는 것을 막는다.

## 쉽게 말하면
정비소가 "점검 끝, 이상 없음"이라고만 하면 브레이크를 봤는지 알 수 없다. "엔진·타이어는 점검, 브레이크는 장비 고장으로 못 봄"이라 적혀 있어야 나머지를 내가 챙길 수 있다.

## 자세히
(출처: Vercel Academy "Verification gates"를 열어 확인, 2026-12-04. 아래 요약의 인용은 한 줄씩이다.)
- **세 가지로 나눠 보고**: 실행한 것(명령과 구체적 결과) / 막힌 것(이유 포함) / 없거나 쓸 수 없던 것. 프롬프트 계약은 "Report exactly what you ran, what was blocked, and what was unavailable."
- **부풀리기 금지**: "Do NOT inflate partial verification into a blanket success claim." 실행하지 않고 "tests pass"라 말하는 것이 막으려는 실패다.
- **예**: 쓰기가 막혀 검증이 제한됐으면 그렇게 적는다. 프로젝트에 테스트가 없으면 없다고 적는다.
- **왜 필요한가(해석)**: "모두 통과" 문장은 올바른 테스트를 돌렸든 엉뚱한 것을 돌렸든 아무것도 안 돌렸든 똑같이 읽힌다. 코드를 쓴 같은 문맥이 검증 결과도 쓰기 때문에 낙관적으로 치우치기 쉽다는 실무자 글이 많지만, 정량 수치는 확인하지 못했다.
- **프롬프트 예**: "끝나면 ① 실행한 명령과 결과 ② 실행하지 못한 검사와 이유 ③ 아예 없는 검사를 각각 적어."
- **보완**: 외부 확인(Stop 훅·CI)은 모델의 자기 보고에 기대지 않는다. [증거 보고 요구](#evidence-reporting)와 함께 쓴다.

## 그림으로 보기
```mermaid
flowchart TD
  R["완료 보고"] --> A["실행함<br/>명령과 결과"]
  R --> B["막힘<br/>이유"]
  R --> C["없음<br/>테스트 부재"]
```
```mermaid
flowchart LR
  X["일부만 확인"] -->|"미실행 명시 없음"| F["전체 성공으로 오해"]
  X -->|"미실행 명시 있음"| S["남은 확인을 사람이 챙김"]
```

## 예시
```
검증 보고
- 실행: pnpm tsc --noEmit → 오류 0건
- 실행: pnpm test auth → 12 passed
- 미실행: e2e 테스트 (브라우저 설치가 막혀 실행 불가)
- 없음: 결제 모듈 테스트는 저장소에 없음
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 미실행 명시 | 못 한 검사를 드러냄 |
| [증거 보고 요구](#evidence-reporting) | 한 검사의 명령·출력을 첨부 |
| [Stop 훅 완료 게이트](#stop-hook-gate) | 하네스가 직접 강제 |

## 더 읽을거리
- [Verification gates (Vercel Academy)](https://vercel.com/academy/build-ai-agent-harness/verification-gates) — 실행·막힘·없음 세 가지 보고 계약(열어 확인).
- [Best practices for Claude Code](https://code.claude.com/docs/en/best-practices) — 증거를 요청하라는 권고(열어 확인).
