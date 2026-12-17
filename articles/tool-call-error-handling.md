# 도구 호출 오류 처리

> 도구 호출이 일부만 실패하거나 지연·제한에 걸릴 때 **오류를 모델에 알리고, 다시 시도하거나 우회하게 하는** 처리 방식.

## 쉽게 말하면
심부름 3개를 시켰는데 하나가 실패했을 때 "못 했어요"라고 이유와 함께 보고해야, 상사가 다른 방법을 지시하거나 다시 시킬 수 있다. 조용히 빠뜨리면 상사는 모든 일이 끝난 줄 안다.

## 자세히
(Anthropic 문서 *Parallel tool use*와 *Writing effective tools for agents*, 직접 읽음)
- **실패도 결과로 돌려준다**: `tool_result`에 `is_error: true`와 설명을 담는다. 실행하지 않은 호출(앞 호출 실패로 건너뜀)도 같은 방식으로 이유를 적어 반드시 하나의 결과를 돌려준다 → [tool_result 짝 맞추기](#tool-result-matching).
- **오류 메시지는 고칠 방법을 말해야**: 불투명한 오류 코드나 스택 트레이스 대신 구체적이고 실행 가능한 안내를 넣는다("날짜를 YYYY-MM-DD로 보내세요") → [실행 가능한 오류 메시지](#actionable-error-messages).
- **부분 실패 처리(해석)**: 병렬 호출 중 일부 실패 시, 성공한 결과는 정상 반환하고 실패한 것만 `is_error`로 표시해 모델이 필요한 재시도만 하게 한다. 부수 효과가 있는 도구(쓰기·결제)는 재시도 시 중복 실행 위험 → **멱등성 키**를 쓴다.
- **재시도 정책(일반 원칙)**: 일시적 오류(타임아웃·429·5xx)는 앱에서 지수 백오프로 재시도한 뒤 그래도 실패하면 모델에 알린다 → [재시도와 지수 백오프](#retry-backoff). 영구 오류(권한·잘못된 인자)는 재시도 없이 모델에 즉시 알려 방법을 바꾸게 한다.
- **속도 제한**: 도구 호출 폭주를 막기 위해 앱 쪽에서 동시 호출 수를 제한하고, 제한에 걸리면 "잠시 후 재시도"가 아니라 상황을 모델에 알려 계획을 바꿀 수 있게 한다(해석).
- **루프 방지**: 같은 호출이 같은 오류로 반복되면 중단 → [반복 횟수 상한](#iteration-cap).

## 그림으로 보기
```mermaid
flowchart TD
    C["도구 호출 실패"] --> T{"일시적 오류?"}
    T -->|"예"| R["앱에서 백오프 재시도"]
    R --> O{"성공?"}
    O -->|"아니오"| E["is_error + 설명을 모델에 전달"]
    T -->|"아니오"| E
    O -->|"예"| OK["정상 tool_result"]
    E --> M["모델이 인자 수정·우회·사용자 보고"]
```
```mermaid
flowchart LR
    P["병렬 3개 호출"] --> A["A 성공"]
    P --> B["B 실패 is_error"]
    P --> C2["C 성공"]
    B --> Re["B만 재시도"]
```

## 예시
```json
{"type":"tool_result","tool_use_id":"toolu_02","is_error":true,
 "content":"주문 12345를 찾을 수 없습니다. order_id는 'ORD-'로 시작하는 문자열입니다. find_order로 먼저 조회하세요."}
```
- 교육 포인트: 에이전트 품질의 상당 부분이 "실패했을 때의 대응 설계"에서 나온다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 도구 호출 오류 처리 | 실패를 모델·앱이 다루는 방식 |
| [재시도와 지수 백오프](#retry-backoff) | 일시적 오류에 앱이 자동 재시도 |
| [에스컬레이션 규칙](#escalation-rules) | 사람에게 넘길 조건 |
| [반복 횟수 상한](#iteration-cap) | 무한 재시도 방지 |

## 더 읽을거리
- [Parallel tool use (Anthropic)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/parallel-tool-use) — is_error 규칙(직접 읽음).
- [Writing effective tools for agents (Anthropic)](https://www.anthropic.com/engineering/writing-tools-for-agents) — 오류 메시지 설계(직접 읽음).
