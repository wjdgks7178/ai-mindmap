# 구조화된 오류 로그

> 오류를 문장 하나로 흘려 쓰지 않고 **필드(키-값)로 나눠 기록**하는 로그. 요청 ID·단계·모델 버전 같은 값으로 검색·집계·추적할 수 있다.

## 쉽게 말하면
병원 진료 기록을 "오늘 좀 아팠음"이라고 자유롭게 쓰면 나중에 못 찾는다. 이름·날짜·증상·처치 칸이 있는 차트로 쓰면 "지난달 열 환자만" 바로 뽑힌다. 구조화 로그는 로그를 차트로 만드는 일이다.

## 자세히
(OpenTelemetry 로그 데이터 모델, 직접 읽음)
- **표준 필드**: `Timestamp`(발생 시각, 나노초), `TraceId`(요청 추적 ID), `SpanId`(처리 구간 ID — 있으면 TraceId도 함께), `SeverityNumber`(심각도), `Body`(메시지 또는 구조화 데이터), `Attributes`(사건별 추가 정보), `Resource`(로그를 낸 서비스 정보, 같은 출처면 공통).
- **심각도 범위**: 1–4 TRACE, 5–8 DEBUG, 9–12 INFO, 13–16 WARN, **17–20 ERROR**, 21–24 FATAL. 17 이상은 오류 기록으로 취급.
- **LLM 파이프라인에 담을 값(해석)**: 파이프라인 단계 이름, 모델 이름·버전, 프롬프트 템플릿 버전(또는 [해시](#prompt-hash-reference)), 입력·출력 토큰 수, 재시도 횟수, 검증 실패 이유 코드. 프롬프트·응답 원문은 개인정보 위험이 있어 기본으로 남기지 않는 편이 안전하다 → [게이트웨이 개인정보 로깅](#gateway-privacy-logging).
- **원칙**: ① 한 줄 = 한 사건(JSON 한 줄) ② 같은 키 이름을 서비스 전체에서 통일 ③ 요청 하나의 모든 로그가 같은 TraceId를 공유 ④ 비밀키·개인정보는 마스킹.
- 참고: OpenTelemetry는 생성형 AI용 속성(`gen_ai.*`) 규약을 별도 저장소로 옮겼다. 속성 이름은 버전에 따라 바뀔 수 있어 쓰기 전에 현행 규약을 확인할 것(이 글에서 직접 확인하지 못함).

## 그림으로 보기
```mermaid
flowchart LR
    A["단계 실행"] --> B["오류 발생"]
    B --> C["JSON 한 줄 기록"]
    C --> D["로그 수집기"]
    D --> E["검색·집계·알람"]
```
```mermaid
flowchart TD
    L["로그 레코드"] --> T["TraceId·SpanId"]
    L --> S["SeverityNumber"]
    L --> BD["Body"]
    L --> AT["Attributes: 단계·모델·토큰·재시도"]
    L --> RS["Resource: 서비스·버전"]
```

## 예시
```json
{"ts":"2026-12-17T03:12:09Z","severity":"ERROR","trace_id":"a1b2","step":"extract","model":"model-x","prompt_v":"v14","retry":2,"error":"schema_mismatch","missing":"due_date"}
```
이 한 줄로 "extract 단계에서 prompt v14 이후 schema_mismatch가 늘었다"를 바로 집계한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [오류에 위치·이유 담기](#error-context-reporting) | 무엇을 담을지의 원칙. 이 글은 담는 형식 |
| 일반 텍스트 로그 | 사람은 읽기 쉽지만 집계가 어렵다 |
| [프롬프트 해시 참조](#prompt-hash-reference) | 원문 대신 식별자만 남기는 기법 |
| [데드 레터 큐](#dead-letter-queue) | 실패 건 자체를 보관. 로그는 기록만 남김 |

## 더 읽을거리
- [OpenTelemetry Logs Data Model](https://opentelemetry.io/docs/specs/otel/logs/data-model/) — 필드·심각도 범위(직접 읽음).
