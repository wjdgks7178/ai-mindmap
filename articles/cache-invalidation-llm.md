# LLM 캐시 무효화

> 저장된 응답·접두사는 **시간(TTL), 입력 변경, 요청별 제어**로 만료·우회해야 오래된 답이 나가지 않는다.

## 쉽게 말하면
냉장고 반찬에 날짜를 적어 두고, 새로 만들었을 때 옛것을 버리는 것과 같다.

## 자세히
(LiteLLM 문서와 Claude 문서를 직접 읽었다.)
- **TTL**: LiteLLM은 캐시 전체 기본 `ttl`과 인메모리·Redis별 기본값, 요청별 `cache={"ttl": 10}`(10초)를 제공한다.
- **요청별 제어**: `no-cache`(캐시 건너뛰고 호출), `no-store`(저장 안 함), `ttl`, `s-maxage`(지정 초보다 오래된 캐시는 거부).
- **제공자 캐싱**: 기본 5분 TTL, 히트 시 갱신. 변경이 생기면 수준별로 무효화된다. 도구 정의가 바뀌면 도구·시스템·메시지 모두, `tool_choice`나 이미지 유무가 바뀌면 시스템·메시지가 무효화된다. 계층은 tools → system → messages.
- 일반 원칙: 프롬프트·모델·지식 베이스를 바꾸면 버전을 키에 넣어 옛 응답이 남지 않게 한다.

## 그림으로 보기
```mermaid
flowchart TD
  C["캐시 항목"] --> T{"TTL 지났나?"}
  C --> V{"프롬프트 버전 변경?"}
  T -->|예| X["무효화"]
  V -->|예| X
```

## 예시
가격표가 바뀐 날 시스템 프롬프트 버전을 올려 이전 응답이 재사용되지 않게 한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| no-cache | 이번 요청만 우회 |
| 무효화 | 저장분을 폐기 |

## 더 읽을거리
- [LiteLLM: Caching](https://docs.litellm.ai/docs/caching/all_caches) — 직접 읽음.
- [Claude Docs: Prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching) — 2026-12-10 기준 앞부분 직접 읽음(뒷부분 약 56,800자는 읽지 못함).
