# key_alias_pattern

> LiteLLM의 **`litellm_settings.key_alias_pattern`을 설정하면 키 별칭이 그 정규식과 일치해야** 키를 만들 수 있어, 별칭 이름 규칙을 강제한다.

## 쉽게 말하면
사원증 번호가 정해진 형식이어야 발급되는 것처럼 키 이름 규칙을 시스템이 검사한다.

## 자세히
(LiteLLM 가상 키 문서 직접 확인.)
- 문서의 필드 표: `key_alias`는 사람이 읽는 이름이며 `litellm_settings.key_alias_pattern`이 설정되면 **별칭이 그 정규식과 일치**해야 한다.
- 용도(일반): 팀·환경·용도를 이름에 넣게 해 지출 귀속과 감사를 쉽게 한다. 예: `team-search-prod-*`.
- 상한 설정 [upperbound](#upperbound-key-params), 지출 추적 [spend attribution](#spend-attribution)과 함께 쓴다.

## 그림으로 보기
```mermaid
flowchart LR
  A["별칭 team-search-prod"] --> P{"정규식 일치?"}
  P -->|예| K["키 생성"]
  P -->|아니오| X["거부"]
```

## 예시
정규식 `^(team|svc)-[a-z]+-(dev|prod)$`로 이름을 강제(예).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 별칭 규칙 | 이름 일관성 |
| 자유 이름 | 추적 어려움 |

## 더 읽을거리
- [LiteLLM: Virtual keys](https://docs.litellm.ai/docs/proxy/virtual_keys) — 직접 읽음.
