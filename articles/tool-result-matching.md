# tool_result 짝 맞추기

> Claude가 한 번에 여러 도구를 호출하면, **호출마다 하나씩** `tool_result`를 만들어 **한 개의 사용자 메시지에 모아** 돌려주고 `tool_use_id`로 짝을 맞춘다. 형식을 어기면 병렬 호출이 깨지거나 오류가 난다.

## 쉽게 말하면
식당에서 세 가지 주문(번호표 1, 2, 3)을 넣었다면 주방은 번호표를 붙여 한 쟁반에 모아 내놓아야 한다. 번호가 빠지거나 쟁반이 나뉘면 손님이 혼란스럽다.

## 자세히
(Anthropic 문서 *Parallel tool use*, 직접 읽음)
- **응답 모양**: 모델이 도구를 부르면 `stop_reason`이 `tool_use`이고, 한 어시스턴트 턴에 `tool_use` 블록이 **여러 개** 있을 수 있다. 각 블록은 고유 `id`를 갖는다.
- **실행 순서는 개발자 몫**: API는 순서를 강제하지 않는다. 동시 실행(`Promise.all`, `asyncio.gather`), 순차, 혼합 모두 가능. 읽기 전용·독립 작업은 병렬이 안전하고, **부수 효과가 있거나 순서가 필요한 도구는 순차**가 낫다.
- **결과 반환 규칙**
  1. `tool_use` 블록 하나당 `tool_result` **하나**.
  2. 모두 **다음 사용자 메시지 한 개**에 담는다.
  3. 각 결과에 `tool_use_id`로 해당 호출과 짝을 맞춘다.
  4. 그 메시지에서 모든 `tool_result` 블록이 **텍스트 앞에** 와야 한다.
- **실행하지 않은 호출**(예: 순차 실행 중 앞 호출이 실패): 생략하지 말고 `is_error: true`와 짧은 설명을 담은 `tool_result`를 돌려준다. 예: `"Not executed: the preceding write_file call failed."`
- **병렬이 끊기는 이유**: 결과를 여러 메시지로 쪼개 보내면 모델이 이후 병렬 호출을 덜 하게 되고, 텍스트를 결과 앞에 두면 형식 오류가 난다(문서의 포맷 규칙 취지). SDK Tool Runner를 쓰면 이 포맷 처리를 대신해 준다.
- **병렬 끄기**: `tool_choice`의 `disable_parallel_tool_use: true`(최상위 파라미터가 아님). `auto`에서는 응답당 최대 하나, `any/tool`에서는 정확히 하나.

## 그림으로 보기
```mermaid
sequenceDiagram
    participant 모델
    participant 앱
    모델->>앱: tool_use A(id=1), tool_use B(id=2)
    앱->>앱: 실행(병렬 또는 순차)
    앱->>모델: 사용자 메시지 1개: tool_result(1), tool_result(2)
```
```mermaid
flowchart TD
    M["한 개의 user 메시지"] --> R1["tool_result(id=1)"]
    M --> R2["tool_result(id=2)"]
    M --> T["텍스트는 그 뒤에만"]
```

## 예시
```python
tool_results = [
  {"type":"tool_result","tool_use_id":tu.id,"content":run(tu)} for tu in tool_uses
]
messages.append({"role":"user","content":tool_results})   # 한 메시지에 모두
```
- 교육 포인트: 대화가 "주문-결과" 번호표로 짝지어진다는 구조를 시각화.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| `tool_use` | 모델의 도구 호출 요청(id 포함) |
| `tool_result` | 앱이 돌려주는 결과(tool_use_id로 짝) |
| [도구 호출 오류 처리](#tool-call-error-handling) | is_error로 실패 전달 |
| [병렬 도구 사용](#parallel-tool-use) | 여러 도구를 한 번에 호출 |

## 더 읽을거리
- [Parallel tool use (Anthropic)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/parallel-tool-use) — 결과 반환 규칙(직접 읽음).
