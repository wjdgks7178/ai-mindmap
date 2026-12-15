# 캐시 미스 진단

> 캐시 미스 진단은 프롬프트 캐싱을 쓰는데도 응답의 `cache_read_input_tokens`가 0이거나 `cache_creation_input_tokens`가 매번 큰 값이 나올 때, **무엇이 캐시된 앞부분을 바꿔 버렸는지** 찾는 일이다.

## 쉽게 말하면
도서관에서 한 번 복사해 둔 앞 50쪽을 다음에도 재사용하려면 앞 50쪽이 한 글자도 바뀌면 안 된다. 누군가 앞쪽 설정 한 줄만 바꿔도 "처음 보는 문서"로 취급되어 다시 복사한다. 그 바뀐 한 줄을 찾는 것이 진단이다.

## 자세히
Anthropic의 effort·thinking 문서에서 확인한 사실이다(2026-12-15).
- **증상**: 응답 `usage`에서 `cache_read_input_tokens=0`, `cache_creation_input_tokens`가 요청마다 큼.
- **문서가 보여 주는 원인 1 — effort 변경**: 해결된 effort 값이 렌더링된 프롬프트에 들어가므로, 요청 사이에 최상위 `output_config.effort`를 바꾸면 이전 턴의 캐시된 접두부가 무효화될 수 있다. 문서의 시험 스크립트에서 `medium`(Opus 5.5 기본)에서 `low`로 바꾸자 세 번째 요청이 `cache_creation_input_tokens=3546`, `cache_read_input_tokens=0`이 되었다(두 번째 요청은 전체 캐시 읽기).
- **원인 2 — thinking 설정 변경**: thinking 구성이나 (구형 모델의) `budget_tokens`를 바꿔도 캐시가 깨질 수 있다.
- **원인 3 — task budget**: `task_budget.remaining`을 클라이언트가 요청마다 줄이면 그 값을 포함한 접두부가 매번 달라져 캐시가 무효화된다. 예산은 처음에 한 번만 설정하고 서버 쪽 카운트다운에 맡기라고 문서가 권한다. 예산 값을 중간에 바꿔도 이전 값으로 만든 캐시와 맞지 않는다.
- **무해한 것**: effort를 모델의 **기본값으로 명시**하는 것은 생략과 같아서 캐시를 깨지 않는다.
- **해결**: 대화 하나 안에서는 effort·thinking 구성을 고정하고, 턴별로 바꾸려면 **메시지별 effort**(베타, 지원 모델)나 메시지별 프롬프트 조정을 쓴다 — 둘 다 이전 캐시 지점을 유지한다.
- **진단 순서**(일반 절차): ① 직전 요청과 현재 요청의 앞부분(시스템 프롬프트·도구 정의·메시지·effort·thinking 설정)을 diff ② 달라진 필드 찾기 ③ 고정 후 재시험.
- 캐시 TTL이 지나서 사라진 경우도 있다. 이 글은 설정 변경 원인에 한정한다.

## 그림으로 보기
```mermaid
flowchart LR
  R1["요청 1: effort=medium"] --> C["캐시 생성"]
  R2["요청 2: 같은 설정"] --> H["캐시 읽기 성공"]
  R3["요청 3: effort=low"] --> X["접두부 변경 → 캐시 미스"]
```
```mermaid
flowchart TD
  M["cache_read = 0"] --> Q1{"effort 바뀜?"}
  Q1 -->|"예"| F1["고정 또는 메시지별 effort"]
  Q1 -->|"아니오"| Q2{"thinking·task budget 바뀜?"}
  Q2 -->|"예"| F2["고정"]
  Q2 -->|"아니오"| Q3["시스템·도구·앞 메시지 diff"]
```

## 예시
```python
u = r.usage
print(u.cache_creation_input_tokens, u.cache_read_input_tokens)
# 2번째 요청에서 read가 0이면 1번째와 설정 차이를 diff
```
- 에이전트가 단계마다 effort를 `low`↔`high`로 바꾸는 코드를 찾아 하나로 고정하거나 메시지별 effort로 바꿨더니 읽기 토큰이 정상화되었다는 식의 점검에 쓴다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 캐시 미스 | 접두부가 달라 재사용 실패 |
| 캐시 만료 | 시간이 지나 사라짐 |
| 메시지별 effort | 캐시를 유지하며 effort를 바꾸는 방법 |
| [작업 예산](#task-budgets) | `remaining`을 요청마다 바꾸면 캐시를 깨는 요인 |

## 더 읽을거리
- [Steering thinking — Prompt caching](https://platform.claude.com/docs/en/build-with-claude/thinking-steering-and-cost) — effort 변경 시 캐시 무효화 예제.
- [Effort — Change effort mid-conversation](https://platform.claude.com/docs/en/build-with-claude/effort) — 캐시를 지키는 방법.
- [Task budgets](https://platform.claude.com/docs/en/build-with-claude/task-budgets) — 캐시와의 상호작용.
