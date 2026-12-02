# 가상 API 키

> LLM 게이트웨이가 팀·프로젝트·사용자별로 발급하는 대리 키. 진짜 제공자 키(OpenAI·Anthropic 등)는 게이트웨이 안에 숨기고, 대리 키마다 예산·호출 한도·쓸 수 있는 모델·유효 기간을 따로 건다.

## 쉽게 말하면
회사 법인카드 한 장을 모두에게 주는 대신, 팀마다 한도가 걸린 체크카드를 나눠 주는 것과 같다. 누가 얼마를 썼는지 보이고, 카드 한 장이 유출돼도 그 카드만 정지하면 된다. 원래 카드 번호(원 키)는 금고에 있다.

## 자세히
(LiteLLM 프록시 공식 문서 "Virtual Keys" 직접 확인 2026-12. 다른 게이트웨이도 비슷한 개념이 있으나 이번에 확인하지 않았다.)
- **구조**: 관리자용 마스터 키(`sk-`로 시작)로 `/key/generate`를 호출해 가상 키를 만든다. Postgres DB(`DATABASE_URL`)가 필요하다. 키는 `user_id`나 `team_id`에 묶어 지출을 합산할 수 있다.
- **예산**: `max_budget`(달러 상한), `budget_duration`(재설정 주기), 여러 창을 쓰는 `budget_limits`(예: 7일·24시간), 일시 증액 `temp_budget_increase`+`temp_budget_expiry`. `upperbound_key_generate_params`로 상한을 두면 넘는 요청은 조정되지 않고 거절된다.
- **속도 제한**: `tpm_limit`(분당 토큰), `rpm_limit`(분당 요청), `max_parallel_requests`(동시 요청).
- **모델 접근**: `models` 목록으로 이 키가 부를 수 있는 모델을 제한. `aliases`로 요청 모델명을 다른 모델 그룹에 매핑하면 클라이언트 코드를 안 바꾸고 모델을 갈아 끼울 수 있다.
- **수명·회전**: `duration`(예: `30d`)이 `expires` 시각이 된다. `/key/{key}/regenerate`로 교체(엔터프라이즈는 유예 기간 `grace_period`), `auto_rotate`로 자동 회전, `/key/block`·`/key/unblock`으로 즉시 정지.
- **왜 쓰나**: ① 원 키가 앱·노트북에 퍼지지 않는다 ② 팀별 비용 귀속과 상한 ③ 유출 시 피해 범위 한정 ④ 모델 정책 일괄 적용. 비용 관리는 [LLM TCO](#llm-run-cost-in-tco) 관점과 이어진다.
- **한계(이 지도의 해석)**: 키 관리 DB·마스터 키가 새 약점이 되므로 마스터 키는 사람이 쓰지 않고 비밀 저장소에 둔다.

## 그림으로 보기
```mermaid
flowchart LR
  A["마케팅팀 앱: 가상 키 A"] --> G["LLM 게이트웨이"]
  B["재무팀 앱: 가상 키 B"] --> G
  G -->|"한도·모델 검사"| K["진짜 제공자 키"]
  K --> P["LLM 제공자"]
```
```mermaid
flowchart TD
  M["마스터 키"] -->|"/key/generate"| V["가상 키 + 예산 + 모델 목록 + 만료"]
  V -->|"유출 시"| X["/key/block 로 정지"]
```

## 예시
재무팀용 키: `models`는 중간 가격 모델 2개, `max_budget` 월 50달러, `rpm_limit` 60, `duration` 90일. 월말에 `/key/info`로 사용액을 확인해 비용을 부서에 청구한다(가상 값, 명령 형식은 문서 기준).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 가상 API 키 | 게이트웨이가 발급하는 한도 있는 대리 키 |
| 원 API 키 | 제공자가 발급한 진짜 키, 게이트웨이 안에만 보관 |
| 마스터 키 | 가상 키를 만드는 관리자 키 |
| [LLM 게이트웨이](#llm-gateway) | 가상 키를 검사·중계하는 서버 |

## 더 읽을거리
- [Virtual Keys (LiteLLM 문서)](https://docs.litellm.ai/docs/proxy/virtual_keys) — 발급·예산·한도·회전 설정과 curl 예(직접 확인, 오픈소스 프로젝트 문서).
