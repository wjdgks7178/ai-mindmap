# effort 변경과 캐시 무효화

> 같은 대화에서 `effort`(또는 사고 설정)를 **요청 사이에 바꾸면 프롬프트 캐시가 깨져** 이미 캐시된 앞부분을 다시 계산·과금하게 된다.

## 쉽게 말하면
도서관에서 책갈피를 꽂아 둔 곳부터 읽으면 빠르지만, 읽는 방식 설정을 바꾸면 책갈피를 모두 버리고 처음부터 읽게 되는 것과 같다.

## 자세히
(Claude 문서 "Steering thinking", 2026-12-16 확인.)
- 연속 요청이 **같은 사고 설정과 같은 effort**를 유지하면 프롬프트 캐시가 보존된다. 해석된 effort 값이 프롬프트에 렌더링되기 때문에 바꾸면 **캐시 브레이크포인트가 무효화될 수 있다**. 구형 `budget_tokens` 변경도 마찬가지.
- 실험(문서 예, Opus 5.5·적응형): 1번째 요청 `cache_creation_input_tokens=3546`, 2번째(같은 설정) `cache_read_input_tokens=3546`로 캐시 적중, 3번째에 effort를 기본 medium에서 `low`로 바꾸자 `cache_creation=3546, cache_read=0`으로 **다시 생성**.
- 기본값을 명시하는 것은 생략과 동일하며 캐시를 깨지 않는다.
- 권고: 대화마다 사고 설정과 상위 effort를 하나로 정해 유지. 턴마다 사고량을 달리해야 하면 **메시지별 effort(베타)** 변경이나 **메시지별 프롬프트 지시**(예: "think hard")를 쓰면 이전 캐시가 유지된다. 이 기능은 지원 모델이 제한적이다.

## 그림으로 보기
```mermaid
flowchart LR
  R1["요청1 effort medium"] --> C["캐시 생성"]
  R2["요청2 effort medium"] --> H["캐시 적중 read"]
  R3["요청3 effort low"] --> X["캐시 미스 재생성"]
```

## 예시
- 에이전트가 단계마다 effort를 바꾸는 설계라면 비용이 올라갈 수 있어, 상위 effort는 고정하고 프롬프트 지시로 조절한다.

## 헷갈리는 것과 비교
| 개념 | 캐시 영향 |
|---|---|
| 상위 effort 변경 | 무효화 가능 |
| 메시지별 effort(베타) | 캐시 유지 |
| 프롬프트 지시(think hard) | 캐시 유지 |

## 더 읽을거리
- [Steering thinking](https://platform.claude.com/docs/en/build-with-claude/thinking-steering-and-cost) — 캐시 실험과 권고.
