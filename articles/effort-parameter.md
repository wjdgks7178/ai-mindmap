# effort 파라미터

> 모델이 **응답 전체에 얼마나 많은 노력(토큰)을 쓸지** 한 줄로 조절하는 설정. Anthropic은 `output_config.effort`(low·medium·high·xhigh·max), OpenAI는 `reasoning.effort`로 제공한다. 생각 깊이, 도구 호출 수, 설명의 상세도에 모두 영향을 준다.

## 쉽게 말하면
같은 직원에게 "빨리 대충"과 "시간 들여 꼼꼼히" 중 어떤 모드로 일할지 정하는 다이얼이다. 낮추면 빠르고 싸지만 어려운 일에서는 덜 깊이 생각한다.

## 자세히
(Anthropic *Effort* 문서, platform.claude.com, 2026-12 기준 직접 읽음)
- **설정**: Messages API에서 `output_config.effort`. 값이 없으면 모델 기본값. 기본값은 대부분 모델이 `high`, **Opus 5.5와 Haiku 5.5는 `medium`**. 기본값과 같은 값을 명시해도 생략과 동일하게 동작한다.
- **적용 범위**: **응답의 모든 토큰**(텍스트, 도구 호출과 인자, 생각)에 영향을 준다. 생각이 있든 없든 동작하고, 낮은 노력은 **더 적고 간결한 도구 호출**을 뜻한다.
- **단계**
  | 단계 | 설명·용도(문서) |
  |---|---|
  | `max` | 토큰 제약 없는 최고 능력. 가장 깊은 추론이 필요한 작업 |
  | `xhigh` | 장기 에이전트·코딩(30분 이상, 수백만 토큰 예산) |
  | `high` | 복잡한 추론·어려운 코딩·에이전트 작업 |
  | `medium` | 속도·비용·성능의 균형, 에이전트 작업 |
  | `low` | 가장 효율적, 단순 작업·서브에이전트 |
  `xhigh`는 모든 모델이 지원하지 않는다.
- **행동 신호이지 엄격한 예산이 아니다**: 낮은 단계에서도 충분히 어려운 문제는 생각하지만 높은 단계보다 덜 생각한다.
- **모델별 지침 요약(문서)**: Fable 5.2는 `high`로 시작, 검증된 이득이 있는 곳에서만 `xhigh`, `max`는 상한 측정용(토큰 비용 무시, 이득은 작은 경우가 많음). Opus 5.5는 `medium` 기본이며 생략하면 Opus 5의 `high`보다 한 단계 낮게 실행된다. Sonnet 5.5는 에이전트·지연 민감 작업은 `medium`에서 시작. Haiku 5.5는 분류·추출·라우팅 같은 대량 작업에 `medium`/`low`. `xhigh`·`max`에서는 `max_tokens`를 크게(예: 64k 이상) 잡는다.
- **응답 길이는 별개**: 문서는 effort가 응답 길이를 안정적으로 바꾸지 못한다고 말한다 — 길이는 프롬프트로 지시한다.
- **생각 설정과의 관계**: `thinking`은 생각 블록을 쓸지, `effort`는 응답 전체의 노력을 정한다. adaptive 모드에서는 effort가 생각 빈도·깊이도 정한다. `adaptive`를 effort 값으로 넣지 말 것 → [생각 토큰 예산](#thinking-tokens-budget).
- **캐시**: 최상위 effort를 요청 사이에 바꾸면 프롬프트 캐시가 깨질 수 있어 한 대화에서는 고정하고, 지원하는 모델은 메시지별 effort 변경으로 캐시를 보존한다.
- **원칙**: 자기 평가로 effort를 스윕해 정한다("이전 모델 설정을 그대로 가져오지 말 것").

## 그림으로 보기
```mermaid
flowchart LR
    L["low: 빠르고 쌈"] --> M["medium"] --> H["high"] --> X["xhigh"] --> Mx["max: 최고·비쌈"]
```
```mermaid
flowchart TD
    E["effort"] --> T["생각 깊이"]
    E --> C["도구 호출 수·간결성"]
    E --> D["설명 상세도"]
```

## 예시
```json
{"model": "claude-sonnet-5-5", "max_tokens": 4096, "output_config": {"effort": "medium"}, "messages": [...]}
```
- 교육 포인트: 같은 모델로 단순 분류는 `low`, 복잡한 설계 검토는 `high`로 쓰는 비용 설계.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| effort | 응답 전체의 노력 수준 |
| `budget_tokens` | 생각 토큰의 목표치(구방식) |
| `max_tokens` | 출력 토큰의 하드 상한 |
| [적응형 사고](#adaptive-thinking) | 모델이 생각 여부·양을 결정 |

## 더 읽을거리
- [Effort (Anthropic)](https://platform.claude.com/docs/en/build-with-claude/effort) — 단계·모델별 권고(직접 읽음).
- [Reasoning guide (OpenAI)](https://developers.openai.com/api/docs/guides/reasoning) — reasoning.effort(직접 읽음).
