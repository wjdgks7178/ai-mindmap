# 종료 사유 대시보드

> 모델 호출이 **왜 멈췄는지**(`stop_reason`)를 사유별 비율로 시간순 집계해 두고, 비율이 평소와 달라지면 프롬프트·한도·작업 난이도가 바뀌었다는 신호로 읽는 모니터링 화면이다.

## 쉽게 말하면
공장 라인에서 "정상 완료 / 불량으로 중단 / 시간 초과로 중단"을 건수만 세어 벽에 붙여 두면, 어느 날 시간 초과가 갑자기 늘었을 때 바로 눈에 띈다. 개별 제품을 일일이 뜯어보지 않아도 라인에 문제가 생겼다는 건 안다. 종료 사유 대시보드가 하는 일이 이것이다.

## 자세히
(Claude Platform 문서 "Handling stop reasons"와 DEV Community 글 "A 200 OK Can Still Be a Broken Answer"를 직접 읽었다.)
- **왜 필요한가**: 잘림·거절은 HTTP 200으로 돌아온다. 상태 코드 점검(`try/except`)으로는 못 잡고, `stop_reason`을 직접 세어야 한다.
- **Claude의 사유 값(문서 기준 7개)**: `end_turn`(정상 완료), `max_tokens`(출력 한도 도달), `stop_sequence`, `tool_use`(도구 호출 요청), `pause_turn`(서버 도구 반복 한도, 기본 10), `refusal`, `model_context_window_exceeded`(컨텍스트 창이 가득 참, 잘린 응답으로 취급).
- **문서가 권하는 기록 항목**: 매 응답의 `stop_reason`과 `usage` 토큰 수, 거절 시 `stop_details`, `stop_sequence`가 어떤 것인지, `pause_turn`·재시도 횟수. 문서는 "`max_tokens` 비중이 오르면 한도가 낮은 것, `refusal` 비중이 오르면 프롬프트·정책 문제"라고 적는다(문서의 모니터링 제안 부분이며 임계값 숫자는 없다).
- **DEV 글의 지표 제안**: 엔드포인트별 `length/max_tokens` 비율(끝까지 가야 하는 곳에서 0이 아니면 이상), `refusal` 비율(프롬프트 변경 직후 급증은 회귀), 예상 밖 사유에 알림, 모든 트레이스에 사유 필드. 한 가지 주의: 종료 사유는 "끝까지 전달됐다"만 말하고 **내용이 유효하다는 보증은 아니므로** 구조화 출력은 스키마 검증을 따로 한다.
- **에이전트 루프에 적용**: 에이전트에선 [종료 사유 기록](#stop-reason-logging)이 원자료이고 대시보드는 그 집계다. 에이전트 종료 사유(성공·반복 상한·예산 소진·정체 감지 등)를 같은 방식으로 세면 "작업이 어려워졌는지"가 보인다. 이 부분은 일반 운영 원칙에 대한 설명이며 위 두 출처가 에이전트 전용 대시보드를 다루는 것은 아니다.
- **정상 비율 기준값**: 읽은 출처에는 사유별 목표 비율이 없다. 임계값은 **자기 서비스의 기준선(baseline)** 에서 정한다.

## 그림으로 보기
```mermaid
flowchart LR
  A["모델 호출"] --> B["stop_reason 기록"]
  B --> C["사유별 집계<br/>시간·엔드포인트"]
  C --> D["대시보드"]
  D --> E{"비율이 기준선에서 벗어남?"}
  E -->|"예"| F["알림·원인 조사"]
  E -->|"아니오"| G["계속 관찰"]
```
```mermaid
flowchart TD
  X["max_tokens 비율 상승"] --> X1["출력 한도 부족 또는 답이 길어짐"]
  Y["refusal 비율 상승"] --> Y1["프롬프트·정책 변경 회귀 의심"]
  Z["반복 상한 종료 증가"] --> Z1["작업이 어려워졌거나 루프 정체"]
```

## 예시
- 매일 오전 대시보드에서 요약 엔드포인트의 `max_tokens` 비율이 0%에서 4%로 올랐다면, 어제 프롬프트에 "자세히"를 추가한 변경이 원인일 수 있다. 한도를 올리거나 지시를 되돌린다.
- 기록 코드 뼈대(문서의 예를 줄인 것):
```python
log.info("stop_reason=%s in=%s out=%s",
         response.stop_reason,
         response.usage.input_tokens,
         response.usage.output_tokens)
```
- 교육 소재: "성공/실패" 두 칸이 아니라 "왜 멈췄는지"를 세는 것만으로 숨은 품질 저하가 보인다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 종료 사유 대시보드 | 사유를 집계·시각화해 추세를 본다 |
| [종료 사유 기록](#stop-reason-logging) | 건별로 남기는 원자료 |
| [최대 반복 횟수](#max-iterations) | 루프를 멈추게 하는 규칙 자체 |
| [정체 감지](#plateau-detection) | 진전 없음을 판정하는 규칙 |

## 더 읽을거리
- [Handling stop reasons (Claude Platform 문서)](https://platform.claude.com/docs/en/build-with-claude/handling-stop-reasons) — 7개 사유 값과 기록 권장 항목(직접 읽음).
- [A 200 OK Can Still Be a Broken Answer (DEV)](https://dev.to/m_t_ramkrushna/a-200-ok-can-still-be-a-broken-answer-check-why-your-llm-stopped-1jmn) — 사유 비율 지표·알림 제안(직접 읽음).
