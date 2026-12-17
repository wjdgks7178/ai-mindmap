# 잘린 출력 처리

> 응답이 `max_tokens`(최대 출력 토큰)에 닿아 **중간에 끊겼을 때** 이를 감지하고 이어 쓰기·재시도·분할로 대응하는 패턴.

## 쉽게 말하면
편지지가 한 장뿐인데 글이 더 길면 문장 중간에서 끝난다. 그때 "끊겼는지 알아채기 → 이어서 쓰게 하기 → 아예 여러 장으로 나눠 쓰기" 순서로 대비하는 것이다.

## 자세히
- **감지**: Anthropic 응답의 `stop_reason`이 `"max_tokens"`면 한도 때문에 끊긴 것(정상 종료는 `end_turn`). OpenAI Responses API는 `status: "incomplete"`와 `incomplete_details.reason: "max_output_tokens"`로 알린다(공식 reasoning 가이드 기준).
- **추론 모델 함정**: 생각 토큰이 한도를 먼저 써 버리면 가시 출력이 비어 있을 수 있다 → [생각 토큰 예산](#thinking-tokens-budget).
- **대응 패턴**
  1. **한도 상향**: 모델의 최대치 안에서 `max_tokens`를 올린다.
  2. **이어쓰기**: 끊긴 텍스트를 어시스턴트 메시지로 넣고 "이어서 계속"을 요청해 이어 붙인다. JSON·코드는 구조가 깨지기 쉬워 위험하다.
  3. **분할 생성**: 처음부터 목차 → 섹션별 호출로 쪼갠다 → [나눠서 생성하기](#chunked-generation).
  4. **스트리밍 + 길이 감시**: 스트림에서 한도 접근을 보고 먼저 정리 요청.
  5. **구조화 출력 검증**: JSON이 닫히지 않았으면 파싱 실패로 판정하고 재시도 대신 분할을 택한다.
- **하지 말 것**: 끊긴 응답을 그대로 사용자에게 전달하거나, 끊김 여부를 확인하지 않고 파이프라인의 다음 단계로 넘기기.

## 그림으로 보기
```mermaid
flowchart TD
    R["응답 수신"] --> C{"stop_reason == max_tokens?"}
    C -->|"아니오"| OK["정상 처리"]
    C -->|"예"| D{"이어붙여도 안전한 형식?"}
    D -->|"문장·문서"| E["이어쓰기 요청"]
    D -->|"JSON·코드"| F["분할 생성으로 재설계"]
```
```mermaid
sequenceDiagram
    participant 앱
    participant 모델
    앱->>모델: 긴 보고서 작성
    모델-->>앱: (한도 도달) 중간에 끊김
    앱->>모델: 위 내용에 이어서 계속
    모델-->>앱: 나머지 부분
```

## 예시
- 보고서 자동 작성: `stop_reason`을 로깅하고 `max_tokens`일 때만 이어쓰기 호출. 3회 이상 이어도 끝나지 않으면 목차 분할 방식으로 전환.
- 교육 포인트: "AI가 말을 하다 만 것"은 오류가 아니라 한도다 — 끊김 신호를 읽는 법.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [최대 출력 토큰](#output-token-limit) | 끊김의 원인이 되는 상한 |
| 잘린 출력 처리 | 끊겼을 때의 대응 |
| [컨텍스트 윈도우](#context-window) | 입력+출력 전체 크기. 이게 차면 다른 오류 |

## 더 읽을거리
- [Reasoning guide (OpenAI)](https://developers.openai.com/api/docs/guides/reasoning) — incomplete 상태와 예약량(직접 읽음).
- [Extended thinking (Anthropic)](https://platform.claude.com/docs/en/build-with-claude/extended-thinking) — max_tokens가 하드 천장임(직접 읽음).
