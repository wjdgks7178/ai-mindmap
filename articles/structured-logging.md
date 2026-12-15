# 구조화 로깅

> **구조화 로깅**은 로그를 자유 문장이 아니라 **이름 붙은 필드(보통 JSON)**로 남기는 방식이다. 사람뿐 아니라 검색 도구와 AI 에이전트가 쉽게 읽고 필터링할 수 있다.

## 쉽게 말하면
일기를 줄글로 쓰면 "3월에 뭘 먹었지?"를 찾기 어렵지만, 표(날짜·장소·메뉴)로 쓰면 바로 걸러진다. 로그를 표 칸이 있는 기록으로 남기는 것이다.

## 자세히
(Better Stack "Log Formatting in Production: 9 Best Practices" 확인, 검색 요약에서 OpenTelemetry 문서 언급. 벤더 블로그가 많아 스키마는 예시로 볼 것. OpenAI 하네스 글은 **구조화 로깅을 기계적으로 강제하는 규칙 중 하나**로 언급한다)
- **JSON으로 남기기**: 항목마다 이름 붙은 필드. Go의 `slog.NewJSONHandler`, Nginx `log_format` JSON 등.
- **레벨**: `"INFO"`, `"ERROR"` 같은 **문자열**(숫자 레벨은 언어마다 달라 읽기 어려움).
- **타임스탬프**: **ISO-8601, UTC**(`2023-09-10T12:34:56.123456789Z`).
- **출처 정보**: 함수·파일·줄, 분산 환경에서는 호스트명/컨테이너 ID. **빌드 버전·커밋 해시**를 넣으면 그 로그를 만든 코드를 정확히 찾는다.
- **스택 트레이스**: 오류에는 포함. 프레임별 구조화가 문자열 한 덩어리보다 낫다.
- **일관된 맥락 필드**: `user_id`처럼 한 개념에 한 이름(`user`, `userID` 혼용 금지), 단위는 이름에(`response_size_bytes`). 공통 필드는 로거에 한 번 묶어 모든 항목에 자동 포함.
- **상관 ID**: 시스템 입구에서 ID를 만들어 요청 전 과정에 전달하고 모든 로그에 넣어 한 요청의 로그를 묶는다. 검색 요약 기준 OpenTelemetry는 trace 필드를 JSON 최상위 필드로 두라고 권한다.
- **민감 정보 제외**: 객체를 통째로 찍지 말고 안전한 필드만(예: 사용자 `ID`만) 기록.
- **주의**: 풍부한 로그는 저장 비용을 키운다 → 로그 레벨·샘플링(검색 요약의 Dash0 경고).
- **에이전트에게 좋은 이유**(해석): `grep`·`jq`로 필드 조건을 정확히 걸 수 있어 "이 요청 ID의 오류 로그만" 같은 질의가 가능하고, 긴 자유 문장보다 컨텍스트를 덜 쓴다.

## 그림으로 보기
```mermaid
flowchart LR
  A["앱 코드: logger.info(event, 필드...)"] --> J["JSON 한 줄"]
  J --> S["수집·검색 도구"]
  S --> Q["필드로 필터: level=ERROR, request_id=..."]
  Q --> AG["사람·에이전트가 원인 파악"]
```
```mermaid
flowchart TD
  R["요청 도착: correlation_id 생성"] --> A["서비스 A 로그에 포함"]
  R --> B["서비스 B 로그에 포함"]
  A --> G["같은 ID로 묶어 조회"]
  B --> G
```

## 예시
```json
{"ts":"2026-12-15T04:12:33.120Z","level":"ERROR","event":"payment_failed",
 "request_id":"req_8f2","user_id":42,"amount_krw":19000,
 "commit":"a1b2c3","error":"card_declined"}
```
```bash
jq 'select(.level=="ERROR" and .request_id=="req_8f2")' app.log
```
- 에이전트 지시: "로그를 남길 때는 JSON 필드로, 이벤트 이름은 snake_case, 요청 ID를 항상 포함해라."

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 구조화 로그 | 필드가 있는 기계 가독 기록 |
| 텍스트 로그 | 사람이 읽기 쉽지만 검색·집계 어려움 |
| 트레이싱 | 요청 흐름 전체를 시간 구조로 기록(로그와 상호 보완) |
| [taste invariants](#taste-invariants) | 구조화 로깅을 강제하는 규칙 묶음 |

## 더 읽을거리
- [Log Formatting in Production: 9 Best Practices (Better Stack)](https://betterstack.com/community/guides/logging/log-formatting) — JSON·ISO-8601·상관 ID.
- [Harness engineering (OpenAI)](https://openai.com/index/harness-engineering/) — 구조화 로깅을 기계적으로 강제하는 항목.
