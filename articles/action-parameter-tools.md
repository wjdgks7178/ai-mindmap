# action 파라미터 도구

> 동작마다 도구를 따로 만들지 않고(`create_pr`, `review_pr`, `merge_pr`), **하나의 도구에 `action` 파라미터를 두어** 동작을 고르게 하는 설계. Claude 문서는 "더 적고 더 유능한 도구가 선택 모호성을 줄이고 도구 표면을 탐색하기 쉽게 만든다"고 권한다.

## 쉽게 말하면
식당 주문 전화번호가 메뉴마다 따로 있다면(피자 전화, 파스타 전화, 음료 전화) 헷갈린다. **대표번호 하나**로 걸고 "무엇을 주문하세요?"라고 묻는 편이 쉽다. 도구도 "PR 도구" 하나에 "만들기·리뷰·병합"을 `action`으로 고르는 식이다.

## 자세히
(Claude 문서 "Define tools"의 Best practices를 2026-12-18에 직접 읽음)
- **문서의 권고**: "Consolidate related operations into fewer tools. Rather than creating a separate tool for every action (`create_pr`, `review_pr`, `merge_pr`), group them into a single tool with an `action` parameter. Fewer, more capable tools reduce selection ambiguity and make your tool surface easier for Claude to navigate."
- **같은 맥락의 Anthropic 도구 설계 글**: 모든 API 엔드포인트를 그대로 감싸지 말고 **목적 중심으로 통합**하라(예: 가용성 확인과 예약을 합친 `schedule_event`). 겹치는 도구가 많으면 에이전트가 혼란스러워진다.
- **스키마 예(해석)**: `{"name": "pull_request", "input_schema": {"properties": {"action": {"enum": ["create","review","merge"]}, ...}}}`. 동작별 필수 파라미터가 다르면 설명에 "action=merge일 때 `pr_id` 필수"처럼 적거나 `oneOf` 구조를 쓴다(strict 모드의 스키마 제약은 확인).
- **장점**: 도구 수 감소 → 도구 정의 토큰 절약, 선택 오류 감소, 관련 동작이 한곳에 문서화.
- **단점·주의**: ① 한 도구의 스키마가 복잡해져 **잘못된 파라미터 조합**이 늘 수 있다 ② 읽기 전용과 파괴적 동작이 한 도구에 섞이면 **권한·확인 정책을 나누기 어렵다**([도구 주석](#tool-annotations)) ③ 동작이 너무 이질적이면 오히려 분리하는 편이 낫다.
- **선택 기준(해석)**: 같은 대상(PR, 일정, 문서)에 대한 CRUD는 통합, 위험도가 다른 동작(읽기 vs 삭제)은 분리하거나 별도 확인 장치를 둔다.

## 그림으로 보기
```mermaid
flowchart LR
    subgraph A["분리"]
        a1["create_pr"]
        a2["review_pr"]
        a3["merge_pr"]
    end
    subgraph B["통합"]
        b1["pull_request(action = create | review | merge)"]
    end
    A -->|"도구 수 감소·선택 모호성 감소"| B
```
```mermaid
flowchart TD
    D{"같은 대상에 대한 동작인가?"} -->|"예, 위험도 비슷"| M["action 파라미터로 통합"]
    D -->|"위험도 다름"| S["분리 또는 확인 정책 분리"]
```

## 예시
```json
{"name": "calendar",
 "description": "일정을 조회·생성·삭제한다. action이 delete일 때만 event_id 필수.",
 "input_schema": {"type": "object",
   "properties": {"action": {"enum": ["list","create","delete"]},
                  "event_id": {"type": "string"}, "date": {"type": "string"}},
   "required": ["action"]}}
```
- 도구 30개를 8개로 통합해 모델의 오선택이 줄고 프롬프트가 짧아진 사례(일반적 경험담, 수치는 환경마다 다름).
- 교육 포인트: "메뉴판을 단순하게" — 사용자(AI)가 고를 선택지를 줄이는 설계.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| action 파라미터 도구 | 한 도구 안에서 동작을 고름 |
| [도구 통합](#tool-consolidation) | 여러 도구·호출을 목적 중심으로 합치는 일반 원칙 |
| [네임스페이스](#tool-namespacing-eval) | 도구 이름에 서비스·리소스 접두어를 붙임 |
| [strict tool use](#strict-tool-use) | 입력 스키마 준수 보장(복잡한 oneOf에는 제약 가능) |

## 더 읽을거리
- [Define tools (Claude 문서)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools) — "action 파라미터로 통합" 권고와 설명 작성 지침을 확인.
- [Writing effective tools for agents (Anthropic)](https://www.anthropic.com/engineering/writing-tools-for-agents) — 목적 중심 통합(`schedule_event`)과 겹치는 도구의 문제를 확인.
