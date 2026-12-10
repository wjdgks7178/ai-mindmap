# 지출 귀속

> LiteLLM은 **키·사용자·팀 단위로 지출(USD)을 기록**해 누가 비용을 썼는지 추적한다.

## 쉽게 말하면
가게 영수증에 부서 이름을 적어 두면 월말에 부서별 비용을 나눌 수 있다.

## 자세히
(LiteLLM 문서 직접 확인.)
- 키 생성 때 `user_id`, `team_id`를 지정하면 지출이 거기에 귀속된다.
- 조회: `GET /key/info?key=...`, `GET /user/info?user_id=...`, `GET /team/info?team_id=...`.
- 기록 대상: completion, chat completion, embedding 엔드포인트 호출.
- 활용: 부서별 청구, 예산 경보, 비정상 지출 탐지.

## 그림으로 보기
```mermaid
flowchart LR
  R["요청"] --> S["지출 기록 USD"]
  S --> K["키"]
  S --> U["사용자"]
  S --> T["팀"]
```

## 예시
`team_id=marketing` 키의 월 지출을 조회해 부서 예산과 비교.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 지출 귀속 | 누가 썼는지 |
| 예산 | 얼마까지 쓸지 |

## 더 읽을거리
- [LiteLLM: Virtual keys](https://docs.litellm.ai/docs/proxy/virtual_keys) — 직접 읽음.
