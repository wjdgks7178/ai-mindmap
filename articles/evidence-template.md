# 증거 보고 양식

> 완료 보고를 **명령 · 출력 · 미실행 항목** 세 칸의 고정 틀로 받는 양식이다. 틀이 있으면 AI가 증거를 빼먹거나 부풀리기 어렵고, 사람이 읽는 시간도 줄어든다.

## 쉽게 말하면
병원 퇴원 요약지에 "처치 내용 / 검사 결과 / 하지 못한 검사" 칸이 있는 것과 같다. 칸이 정해져 있으면 빈칸이 곧 경고 신호가 된다.

## 자세히
(출처: Claude Code "Best practices"와 Vercel Academy "Verification gates", 2026-12-04 열어 확인. 양식의 칸 구성은 두 출처의 요구를 합친 **해석**이다.)
- **Best practices의 요구**: 실행한 명령과 출력, 또는 스크린샷을 달라고 한다. "All tests pass"만으로는 정보가 거의 없고, 출력을 읽는 것이 검사를 다시 돌리는 것보다 빠르다.
- **Vercel의 요구**: 실행한 것·막힌 것(이유)·없던 것을 따로 적고, 부분 검증을 전체 성공으로 부풀리지 말라.
- **권장 칸**: ① 변경 요약 ② 실행한 명령 ③ 출력 원문 일부(통과·실패 수) ④ 미실행·실패 항목과 이유 ⑤ 남은 위험.
- **위치**: `CLAUDE.md`나 작업 프롬프트에 넣거나, 훅·스킬이 끝날 때 이 형식을 강제하도록 만든다.
- **한계**: 양식을 채워도 값이 거짓일 수 있다. 중요한 변경은 [재실행 스팟 체크](#spot-recheck)를 한다.

## 그림으로 보기
```mermaid
flowchart TD
  T["증거 보고 양식"] --> A["변경 요약"]
  T --> B["명령"]
  T --> C["출력 원문"]
  T --> D["미실행·이유"]
  T --> E["남은 위험"]
```
```mermaid
flowchart LR
  F["양식 칸이 비어 있음"] --> W["사람이 의심할 신호"]
```

## 예시
```
## 완료 보고
- 변경: 로그인 실패 메시지 수정 (src/auth.ts)
- 명령: pnpm test auth → "12 passed, 0 failed"
- 명령: pnpm tsc --noEmit → 오류 0건
- 미실행: e2e (브라우저 설치 불가)
- 남은 위험: 모바일 화면 미확인
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 증거 보고 양식 | 보고의 틀 |
| [증거 보고 요구](#evidence-reporting) | 증거를 달라는 습관 |
| [미실행 명시](#not-run-disclosure) | 양식의 한 칸 |
| [재실행 스팟 체크](#spot-recheck) | 양식 값이 맞는지 확인 |

## 더 읽을거리
- [Best practices for Claude Code](https://code.claude.com/docs/en/best-practices) — 증거 요청 권고(열어 확인).
- [Verification gates (Vercel Academy)](https://vercel.com/academy/build-ai-agent-harness/verification-gates) — 실행·막힘·없음 보고(열어 확인).
