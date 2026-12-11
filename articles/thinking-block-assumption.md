# 생각 블록 가정의 함정

> "모든 어시스턴트 응답이 생각(thinking) 블록으로 시작한다"고 **가정하고 코드를 짜면** 오류가 난다. Claude의 적응형 생각에서는 요청마다 생각 여부를 모델이 정하며, 단순한 요청이나 도구 결과만 처리하는 후속 요청에는 생각 블록이 아예 없을 수 있다.

## 쉽게 말하면
회의록 담당자가 "발언자는 항상 먼저 메모장을 펼친다"고 믿고 양식을 만들었다. 그런데 간단한 질문에는 발언자가 메모장 없이 바로 답한다. 양식이 "메모장 칸이 비면 오류"로 되어 있으면 정상적인 발언도 오류 처리된다.

## 자세히
(Anthropic 문서 "Steering thinking"·"Effort" 직접 읽음, 2026-12-11. 모델별 동작은 문서 시점 기준이며 바뀔 수 있다.)
- **적응형 생각**: 모델이 요청마다 입력의 복잡도를 평가해 생각할지·얼마나 할지 결정한다. 간단한 사실 질문은 생각 블록 없이 바로 답할 수 있다. 문서는 **"모든 어시스턴트 턴이 생각 블록으로 시작한다고 가정하는 애플리케이션 로직을 만들지 말라"**고 명시한다.
- **어느 effort에서도 보장 없음**: 어떤 effort 수준도 모든 요청에 생각 블록을 보장하지 않는다. 도구 사용 루프에서는 새 사용자 입력 직후 요청에 추론이 몰리고, **도구 결과만 처리하는 후속 요청은 `xhigh`·`max`에서도 생각을 건너뛸 수 있다.** 대화가 길어질수록 요청당 생각량이 줄어드는 경향도 있다.
- **턴 검증**: 어시스턴트 턴이 생각 블록으로 시작할 필요는 없다. 생각 없이 나온 턴은 그대로 유효한 이력이고, 다른 생각 설정으로 시작한 대화를 이어 가도 이력을 고칠 필요가 없다. 다만 생각 블록이 **있을 때는 수정 없이 그대로** 돌려보내야 하며, 특히 도구 사용에서는 도구 호출의 근거 추론을 담고 있다. 레거시 수동 예산 모드는 마지막 어시스턴트 턴이 생각 블록으로 시작해야 하는 별도 규칙이 있다.
- **흔한 버그**
  1. `response.content[0].thinking`처럼 첫 블록을 생각이라고 가정 → 생각이 없으면 `IndexError`나 타입 오류.
  2. 생각 블록 개수·길이로 "모델이 일했는지" 판정 → 쉬운 요청에선 0이 정상.
  3. UI가 "생각 중…" 접힘 영역을 항상 기대 → 빈 영역 깨짐.
- **올바른 처리**: 블록을 **type으로 순회**해 `thinking`·`text`·`tool_use`를 각각 분기하고, 없으면 건너뛴다. 과금은 표시와 무관하게 전체 생각 토큰이 청구된다(`display: "omitted"`여도 동일; 상세는 `usage.output_tokens_details.thinking_tokens`).
- **관련**: 모델별로 생각 없이 응답하게 하는 설정(`between_tools`, 일부 모델의 `disabled`)과 effort 조합에 제약이 있다. 그런 설정을 쓰는 경우에도 코드는 블록 부재를 견뎌야 한다.

## 그림으로 보기
```mermaid
flowchart TD
  R["응답 content 블록들"] --> L["type별로 순회"]
  L --> T{"thinking?"}
  T -->|"있음"| P["그대로 보존·표시"]
  T -->|"없음"| S["건너뜀 — 정상"]
  L --> X["text·tool_use 처리"]
```
```mermaid
flowchart LR
  Q1["쉬운 질문"] --> N["생각 블록 없음"]
  Q2["어려운 질문"] --> Y["생각 블록 있음"]
  Q3["도구 결과만 처리"] --> N2["xhigh에서도 없을 수 있음"]
```

## 예시
```python
for block in response.content:
    if block.type == "thinking":
        log(block.thinking)      # 있을 때만
    elif block.type == "text":
        print(block.text)
    elif block.type == "tool_use":
        run_tool(block)
```
- 나쁜 코드: `thinking = response.content[0].thinking`

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 생각 블록 가정 | 항상 있다고 믿는 오류 |
| 적응형 생각 | 요청마다 모델이 생각 여부 결정 |
| effort | 생각 빈도·깊이의 소프트 신호, 보장 아님 |
| [조절 효과 측정](#steering-measurement) | 생각 블록 비율을 실제로 재서 확인 |

## 더 읽을거리
- [Steering thinking (Anthropic 문서)](https://platform.claude.com/docs/en/build-with-claude/thinking-steering-and-cost) — 생각 여부 결정과 턴 검증, 직접 읽음.
- [Effort (Anthropic 문서)](https://platform.claude.com/docs/en/build-with-claude/effort) — effort와 생각의 관계, 직접 읽음.
