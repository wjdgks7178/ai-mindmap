# thinking 서명(signature)

> Claude API의 thinking 블록에 붙는 **`signature` 필드**. 숨겨진(또는 요약된) 추론의 암호화된 전체 내용을 담아, 다음 대화 턴에서 **블록을 그대로 돌려보내면 서버가 원래 추론을 복원**해 쓴다.

## 쉽게 말하면
시험 답안지의 "풀이 과정"을 봉인한 봉투다. 학생(모델)은 봉투 안에 전체 풀이가 있고, 화면에는 요약만 보여 줄 수 있다. 다음 문제를 풀 때 봉투를 뜯지 않고 그대로 제출해야 이어서 쓸 수 있다.

## 자세히
Anthropic *Thinking*, *Extended thinking* 문서(platform.claude.com, 열람 2026-12):
- **thinking 블록**은 응답에서 `text` 블록 앞에 온다. 블록의 텍스트는 **원본 추론이 아니라 요약**이며, `display`로 반환 여부를 제어한다.
- **`display` 값**: `"summarized"`(요약 텍스트 반환, Opus 4.6·Sonnet 4.6 및 이전 모델의 기본), `"omitted"`(`thinking` 필드는 비고 `signature`만 암호화된 전체 추론을 담음, Claude 5 계열과 Opus 4.8 등 최신 모델의 기본), `"updates"`(베타, 도구 호출 사이의 짧은 진행 메모만 텍스트로). 두 값 모두 **같은 비용으로 과금**되고 멀티턴에서 같은 방식으로 되돌려 보낸다. `signature` 값 자체는 `display`와 무관하게 동일.
- **멀티턴 규칙**: 블록을 **변경 없이** 돌려보낸다. 서버가 `signature`를 복호화해 원래 추론으로 프롬프트를 재구성한다. 돌려보내는 블록의 `thinking` 필드에 넣은 텍스트는 `omitted`일 때 무시된다.
- **스트리밍**: `omitted`에서는 `thinking_delta`가 빈 문자열이고 이어서 `signature_delta`만 오므로 최종 텍스트가 더 빨리 시작된다(첫 텍스트 토큰까지 지연이 줄어듦).
- **모델 차이**: Claude 5 이상은 thinking이 이미 켜져 있고(별도 설정 불필요) `display` 기본이 `omitted`. Opus 4.6·Sonnet 4.6·Opus 4.7/4.8은 `thinking: {type: "adaptive"}`로 켠다. 수동 `budget_tokens`(extended thinking)는 4.7 이상 모델에서 400 오류.
- 한계: 이 글은 문서 요약이며 서명의 암호 방식 세부는 문서가 공개하지 않는다.

## 그림으로 보기
```mermaid
sequenceDiagram
  participant C as 클라이언트
  participant A as API
  C->>A: 질문
  A-->>C: thinking 블록(요약·signature) + 답
  C->>A: 다음 질문 + thinking 블록 그대로
  A->>A: signature 복호화로 원래 추론 복원
```
```mermaid
flowchart LR
  S["display: summarized"] --> T1["요약 텍스트 + signature"]
  O["display: omitted"] --> T2["빈 thinking + signature"]
```

## 예시
- 도구 호출 에이전트: 응답의 thinking 블록을 수정·삭제하지 않고 다음 요청 messages에 그대로 포함.
- 교육 활용: "봉인된 풀이를 열지 말고 다음 장에 첨부"하는 비유.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| signature | 암호화된 추론 전체(연속성용) |
| 요약된 thinking | 사람이 읽을 요약 텍스트 |
| 프롬프트 캐싱 | 입력 재사용 비용 절감 |
| [thinking 표시 모드](#thinking-display-modes) | summarized/omitted/updates |

## 더 읽을거리
- [Thinking (Anthropic)](https://platform.claude.com/docs/en/build-with-claude/thinking) — display·서명·스트리밍.
- [Extended thinking (Anthropic)](https://platform.claude.com/docs/en/build-with-claude/extended-thinking) — 수동 예산 모드와 이전(마이그레이션).
