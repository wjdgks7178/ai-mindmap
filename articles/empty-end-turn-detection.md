# 빈 end_turn 탐지

> `stop_reason`이 `end_turn`인데 내용이 거의 없는(2~3토큰, 콘텐츠 없음) 응답을 알아채는 검사. 겉보기엔 정상 종료라 대시보드에서 놓치기 쉽다.

## 쉽게 말하면
직원에게 일을 시켰더니 "끝났습니다"라고만 하고 빈 보고서를 낸 상황이다. 종료 표시(`end_turn`)만 보면 성공처럼 보이니, 보고서가 비었는지 따로 확인해야 한다.

## 자세히
(Anthropic Messages API "Handling stop reasons" 문서 직접 확인 2026-12)
- **현상**: Claude가 빈 응답(2~3토큰, 내용 없음)과 `stop_reason: "end_turn"`을 돌려주는 경우가 있다. **주로 도구 결과(tool_result) 뒤에** 일어난다.
- **원인(문서)**:
  1. `tool_result` 블록 바로 뒤에 텍스트 블록을 덧붙이면 대화 기록에 "도구 결과마다 사용자 텍스트가 따라붙는" 패턴이 생겨, Claude가 그 패턴을 따라 턴을 끝낸다.
  2. 이미 끝난 Claude의 응답을 아무것도 더하지 않고 그대로 되돌려 보낸 경우.
- **해결(문서)**: 도구 결과는 **추가 텍스트 없이 `tool_result`만** 보낸다. 그래도 비면 **새 사용자 메시지**로 이어 가기 프롬프트("Please continue")를 넣는다. 빈 응답을 다시 보내지 않는다.
- **탐지 규칙(이 지도의 제안)**: `stop_reason == "end_turn"` 이고 텍스트 블록이 없거나 글자 수가 임계값 미만이면 "빈 종료"로 카운트한다. 대시보드에서는 정상 종료와 분리해 비율을 본다([종료 사유 대시보드](#stop-reason-dashboard)). 비율이 갑자기 오르면 메시지 조립 코드 변경을 의심한다.
- **재시도 상한**: 이어 가기 프롬프트를 무한 반복하지 않도록 횟수를 제한한다([반복 도구 호출 검출](#repeated-tool-call-detection)과 같은 맥락).

## 그림으로 보기
```mermaid
flowchart TD
  R["응답 수신"] --> Q{"end_turn 이고<br/>내용 비어 있음?"}
  Q -->|아니오| OK["정상 처리"]
  Q -->|예| C["메시지 구조 점검<br/>tool_result 뒤 텍스트 제거"]
  C --> N["새 user 메시지로 이어 가기<br/>횟수 제한"]
```

## 예시
```python
if resp.stop_reason == "end_turn" and not any(b.type=="text" and b.text.strip() for b in resp.content):
    metrics.incr("empty_end_turn")
    messages.append({"role": "user", "content": "Please continue"})
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 빈 end_turn | 정상 종료 표시지만 내용이 없음 |
| max_tokens | 한도에서 잘림 |
| refusal | 정책상 거절(stop_details 있음) |
| [종료 후 스키마 검증](#schema-validation-after-stop) | 내용은 있으나 형식이 틀림 |

## 더 읽을거리
- [Handling stop reasons (Anthropic)](https://platform.claude.com/docs/en/build-with-claude/handling-stop-reasons) — 빈 end_turn 원인과 해결(직접 읽음).
