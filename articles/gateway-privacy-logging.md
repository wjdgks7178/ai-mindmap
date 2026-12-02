# 게이트웨이 로그의 개인정보 처리

> LLM 게이트웨이가 남기는 프롬프트·응답 로그에는 고객 이름·주민번호·사내 기밀이 섞일 수 있다. 무엇을 기록하고, 얼마나 보관하고, 어떻게 가릴지 정하는 정책과 설정을 말한다.

## 쉽게 말하면
CCTV는 안전을 위해 달지만, 영상에 개인이 그대로 찍힌다. 그래서 얼굴을 흐리게 하거나, 보관 기간을 정하거나, 특정 구역은 녹화하지 않는다. 게이트웨이 로그도 비용·디버깅에 필요하지만 대화 내용은 필요한 만큼만, 가려서 남겨야 한다.

## 자세히
(LiteLLM 로깅·Presidio 가드레일 공식 문서 직접 확인 2026-12. 다른 게이트웨이도 비슷한 기능이 있을 수 있으나 확인하지 않았다. 법적 요건은 이 글이 다루지 않으니 법무·보안팀 확인 필요.)
- **세 가지 선택지**: ① 내용을 아예 안 남김 ② 남기되 가림(마스킹) ③ 보관 기간을 제한.
- **내용 제외**: `turn_off_message_logging: True`(`litellm_settings`)면 메시지·응답이 로깅 제공자로 가지 않는다. 지출 같은 메타데이터는 계속 추적된다. 요청별로는 헤더 `x-litellm-enable-message-redaction: true`(베타), 요청 본문 `"no-log": true`.
- **식별 정보 제거**: `redact_user_api_key_info: true`면 해시된 토큰·사용자 ID·팀 ID를 로그에서 뺀다(Langfuse·OpenTelemetry·Logfire·ArizeAI 지원).
- **클라이언트 우회 통제**: 클라이언트가 가림을 끄려는 헤더를 보내도 키·팀 메타데이터에 `allow_client_message_redaction_opt_out: true`가 있을 때만 받아들이고 그 외엔 무시한다. 정책을 서버가 쥔다는 뜻.
- **PII 마스킹(Presidio)**: 별도 Analyzer·Anonymizer 컨테이너가 개인정보를 찾고 엔터티별로 `MASK`(`<PERSON>`로 치환) 또는 `BLOCK`(요청 거절). 모드: `pre_call`(호출 전 입력), `post_call`(입출력), `logging_only`(**로그에만** 마스킹, 실제 API 트래픽은 그대로), `pre_mcp_call`. 신뢰도 임계값 `presidio_score_thresholds`와 언어 `presidio_language`(기본 영어)를 정할 수 있다. 영어 중심 도구이므로 한국어 개인정보(주민번호 등) 인식률은 사용 전에 직접 시험해야 한다(이 지도의 주의).
- **기본 로깅**: 문서에 따르면 Langfuse에는 기본으로 LiteLLM 고유 필드가 기록되지 않고 태그를 따로 지정해야 한다.
- **보관**: 지출 로그의 보존 설정은 이번에 확인한 페이지에 없어 못 적는다. 직접 DB 보존 정책을 정한다.
- **운영 원칙(이 지도의 정리)**: 최소 수집, 접근 권한 제한, 보관 기간 명시, 마스킹 후 저장, 사용자 안내. 에이전트가 쓰는 [가상 API 키](#virtual-api-keys)별로 정책을 다르게 거는 방식도 가능하다.

## 그림으로 보기
```mermaid
flowchart LR
  U["사용자 프롬프트"] --> P["PII 탐지: Presidio"]
  P -->|"MASK"| M["가려서 모델에 전달"]
  P -->|"BLOCK"| X["요청 거절"]
  M --> L["로그: 마스킹본만 저장"]
```
```mermaid
flowchart TD
  A["로그 정책"] --> B["내용 제외 no-log"]
  A --> C["식별자 제거"]
  A --> D["마스킹 후 저장"]
  A --> E["보관 기간 제한"]
```

## 예시
인사팀 챗봇 키는 `turn_off_message_logging`을 켜 비용 지표만 남기고, 고객지원 키는 이메일·전화번호를 `MASK`하고 `logging_only`로 로그만 가린다. 신용카드 번호는 `BLOCK`해 모델에 아예 보내지 않는다(가상 구성).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 로그 마스킹 | 저장되는 기록만 가림 |
| 호출 전 PII 마스킹 | 모델에게 가기 전부터 가림 |
| 로그 끄기 | 내용을 아예 남기지 않음 |
| [LLM 게이트웨이](#llm-gateway) | 이 모든 정책을 한 곳에서 거는 중간 서버 |

## 더 읽을거리
- [Logging (LiteLLM)](https://docs.litellm.ai/docs/proxy/logging) — 메시지 가림·no-log 설정(직접 확인).
- [PII masking (LiteLLM + Presidio)](https://docs.litellm.ai/docs/proxy/guardrails/pii_masking_v2) — MASK/BLOCK과 모드(직접 확인).
