# 생각 표시 옵션 (thinking display)

> Claude API에서 사고 블록의 **내용을 어떻게 돌려줄지** 정하는 `display` 설정. `summarized`(요약 텍스트), `omitted`(빈 필드 + 서명), `updates`(베타: 도구 호출 사이 진행 업데이트만 읽을 수 있게).

## 쉽게 말하면
연습장(사고)을 손님에게 보여 줄지 정하는 스위치다. 요약본만 보여 줄 수도, 아예 안 보여 줄 수도 있다. 안 보여 줘도 연습장 비용은 똑같이 든다.

## 자세히
(Claude 문서 "Thinking", 2026-12-16 확인.)
- `"summarized"`: 사고 블록에 **요약된 사고 텍스트**. 기본값은 Opus 4.6, Sonnet 4.6 이하 모델. 어떤 설정도 **원본 CoT는 돌려주지 않는다**("No display setting returns the raw chain of thought").
- `"omitted"`: `thinking` 필드가 **비어** 있고 `signature`에 암호화된 전체 사고가 들어 있어 멀티턴 연속성을 유지한다. 기본값: Fable 5.x, Mythos 5.x, Opus 5/5.5, Sonnet 5/5.5, Opus 4.7/4.8, Haiku 5.5 등.
- `"updates"`(베타, 헤더 `thinking-display-updates-2026-08-18`): `omitted`처럼 비어 있되 도구 호출 사이 모델이 쓰는 짧은 **진행 업데이트**가 텍스트로 온다.
- `omitted`의 이점: 스트리밍에서 서버가 사고 토큰을 흘려보내지 않아 **첫 텍스트 토큰이 빨라진다**. 청구는 `display`와 무관하게 동일(전체 사고 토큰) — [생각의 비용](#cost-latency-of-thinking) 참고.
- 멀티턴: 사고 블록은 **수정 없이** 되돌려 보낸다(수정하면 400 오류; omitted 블록의 빈 필드에 넣은 텍스트만 무시됨). 서명은 `display`와 무관하게 같고 턴 사이 `display`를 바꿔도 된다.
- 적응형 사고에서 모델이 생각을 건너뛰면 `display`와 상관없이 사고 블록이 없다.

## 그림으로 보기
```mermaid
flowchart TD
  T["모델의 전체 사고"] --> D{"display"}
  D -->|"summarized"| S["요약 텍스트 + signature"]
  D -->|"omitted"| O["빈 thinking + signature"]
  D -->|"updates 베타"| U["빈 thinking + 진행 업데이트"]
  S --> B["청구는 전체 사고 토큰 기준"]
  O --> B
```

## 예시
```json
"thinking": {"type": "adaptive", "display": "summarized"}
```
- 사용자에게 사고를 안 보여 주는 앱이면 `omitted`로 응답 시작을 앞당긴다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| display | 어떻게 돌려줄지 |
| effort | 얼마나 생각할지 |
| signature | 암호화된 원본, 다음 턴 연속성용 |

## 더 읽을거리
- [Thinking (Claude 문서)](https://platform.claude.com/docs/en/build-with-claude/thinking) — display·서명·스트리밍.
