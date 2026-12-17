# tool_choice와 프롬프트 캐시

> `tool_choice` 값을 요청마다 바꾸면 **메시지 부분의 프롬프트 캐시가 무효화**된다. 도구 정의와 시스템 프롬프트는 캐시에 남지만 대화 내용은 다시 처리되므로 비용·지연이 늘 수 있다.

## 쉽게 말하면
책의 앞 100쪽을 이미 읽어 두면 이어 읽기가 빠르다. 그런데 "읽는 규칙"을 바꾸면 처음 대화 내용부터 다시 읽어야 한다. 도구는 그대로 두고 규칙만 바꿔도 대화 부분은 다시 계산된다.

## 자세히
(Anthropic 문서 *Define tools*, 직접 읽음)
- **규칙**: 프롬프트 캐싱을 쓸 때 `tool_choice` 변경은 **캐시된 메시지 블록을 무효화**한다. **도구 정의와 시스템 프롬프트는 캐시된 채로** 남고, **메시지 내용은 다시 처리**해야 한다.
- **비슷한 사례(다른 설정)**: 생각 설정을 바꿔도 캐시가 깨진다 — 확장 사고의 `budget_tokens`를 바꾸면 메시지 수준 캐시 중단점이 무효화되고, 공식 실험에서 예산을 4,000→8,000으로 바꾼 세 번째 요청에서 `cache_creation_input_tokens=1370`으로 캐시가 다시 만들어졌다 → [생각 설정과 캐시 무효화](#thinking-cache-invalidation).
- **설계 요령(해석)**
  1. 에이전트 루프 중간에 `tool_choice`를 자주 바꾸지 않는다. 가능하면 `auto`로 고정하고 프롬프트로 유도.
  2. 꼭 강제해야 하는 단계(예: 마지막 정리 단계)는 별도 요청이나 별도 대화로 분리하면 메인 대화의 캐시를 보호한다.
  3. 도구 목록을 요청마다 바꾸는 것도 캐시에 영향을 줄 수 있으니(도구 정의는 캐시 접두부의 일부), 정적 부분을 앞에 두고 변하는 부분을 뒤에 둔다.
  4. 응답의 `usage`(`cache_read_input_tokens`, `cache_creation_input_tokens`)로 실제 적중 여부를 확인한다.
- **비용 감각**: 캐시 적중은 입력 단가를 크게 낮추지만(요금표 확인) 무효화되면 전체 대화를 다시 입력 단가로 처리한다. 긴 대화일수록 손실이 크다.

## 그림으로 보기
```mermaid
flowchart LR
    R1["요청 1: auto"] --> C["캐시: 도구·시스템·메시지"]
    R2["요청 2: tool_choice 변경"] --> K["도구·시스템 유지"]
    R2 --> X["메시지 부분 재처리"]
```
```mermaid
flowchart TD
    A["강제가 필요한 단계"] --> S["별도 요청으로 분리"]
    S --> P["메인 대화 캐시 보호"]
```

## 예시
- 에이전트가 10턴 동안 `auto`로 작업한 뒤 마지막에 `tool_choice: {"type":"tool","name":"submit"}`로 바꾸면, 앞의 10턴 대화가 다시 비싼 입력으로 계산된다. 대신 마지막 지시를 프롬프트에 넣고 `auto`를 유지.
- 교육 포인트: "설정 하나 바꿨을 뿐인데 비용이 오른" 사례로 캐시 개념 설명.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [프롬프트 캐싱](#prompt-caching) | 반복 입력을 저렴하게 재사용 |
| tool_choice 변경 | 메시지 캐시 무효화 원인 |
| [생각 설정과 캐시](#thinking-cache-invalidation) | 생각 모드·예산 변경도 같은 효과 |
| [강제 호출의 제약](#forced-tool-limits) | tool_choice 강제 자체의 제약 |

## 더 읽을거리
- [Define tools (Anthropic)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools) — tool_choice와 캐시 안내(직접 읽음).
- [Extended thinking (Anthropic)](https://platform.claude.com/docs/en/build-with-claude/extended-thinking) — 생각 예산 변경과 캐시(직접 읽음).
