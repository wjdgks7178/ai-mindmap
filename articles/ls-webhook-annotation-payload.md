# 주석 웹훅 payload

> Label Studio가 주석 생성·수정 때 보내는 웹훅 HTTP POST의 내용이다. 웹훅 설정에서 "payload 보내기"를 켜면 주석 본문이 오고, 끄면 `action`만 온다. ML 백엔드를 연결할 때 자동으로 만들어지는 웹훅은 기본 payload에 주석 본문이 없다.

## 쉽게 말하면
택배 알림 문자가 "배송 완료"라고만 오는 것과 "배송 완료, 현관 앞, 사진 첨부"까지 오는 것의 차이다. 문자만 오면 내용을 보려고 직접 조회해야 한다.

## 자세히
(Label Studio 공식 문서 저장소 `HumanSignal/label-studio`의 `webhooks.md`, `webhook_reference.md`, `ml_create.md`를 직접 읽음. 2026-11-29 기준 develop 브랜치.)
- **기본 구조**: 이벤트가 발생하면 설정한 URL로 POST. 본문은 `{"action": "ANNOTATION_CREATED", ...}` 형태. 프로젝트 수준 이벤트는 작업·주석 생성/수정/삭제 등이다.
- **payload 옵션**: UI에서 웹훅을 만들 때 payload 전송 여부를 고를 수 있다. 문서는 기본이 "보냄"이고, 보내지 않으면 `action` 키만 전송된다고 한다.
- **`ANNOTATION_CREATED` payload 필드(문서 표)**: `annotation.id`, `annotation.result`(주석 JSON), `annotation.task`, `annotation.completed_by`, `annotation.was_cancelled`(건너뛴 작업이면 true), `annotation.ground_truth`, `annotation.lead_time`(걸린 초), `annotation.prediction`(주석 시점에 본 예측), `project`(프로젝트 전체 필드). 프로젝트 통계 필드(`task_number`, `finished_task_number` 등)도 함께 온다.
- **ML 백엔드와의 관계**: LS 1.4.1부터 ML 백엔드를 추가하면 주석 생성·수정 시 이를 알리는 웹훅이 자동 생성된다. ML 백엔드 문서는 이 기본 웹훅의 payload에는 주석 자체가 들어 있지 않다고 설명하며, 해결책으로 웹훅을 수정해 전체 payload를 보내거나 주석 ID로 API·SDK로 조회하라고 안내한다. `fit(event, data)`의 `data`가 바로 이 payload다.
- **주의**: 위 두 문서는 서로 다른 기본값처럼 읽힌다(웹훅 가이드는 기본 payload 전송, ML 문서는 자동 웹훅에는 주석 없음). 자동 웹훅은 payload 전송이 꺼진 상태로 만들어진다는 것이 가장 자연스러운 해석이지만 소스 코드로 확인하지는 않았다(제안).
- **운영 한계(문서)**: 웹훅 연결은 1초 타임아웃(환경 변수 `WEBHOOK_TIMEOUT`로 조정), 실패해도 재시도하지 않는다. 따라서 `fit()`에서 무거운 학습을 동기로 하지 말아야 한다(제안: 큐에 넣고 바로 반환).

## 그림으로 보기
```mermaid
sequenceDiagram
  participant LS as Label Studio
  participant ML as ML 백엔드
  LS->>ML: POST action만 (기본 자동 웹훅)
  ML->>LS: GET 주석 by ID (API 조회)
  LS-->>ML: 주석 본문
  ML->>ML: fit 실행
```
```mermaid
flowchart TD
  W["웹훅 설정"] --> A{"payload 전송?"}
  A -->|"예"| F["annotation.result 포함"]
  A -->|"아니오"| O["action 키만"]
```

## 예시
- 능동 학습: `ANNOTATION_CREATED` 수신 시 `project.finished_task_number`가 임계값을 넘으면 재학습을 시작.
- 교육 활용: "알림만 오는 방식 vs 내용까지 오는 방식" 비교로 이벤트 기반 설계를 설명.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 주석 웹훅 payload | 이벤트와 함께 오는 데이터 |
| [predict·fit 구현](#ml-backend-predict-fit) | payload를 받는 fit 메서드 |
| 예측 `annotation.prediction` | 작업자가 본 예측 정보 |

## 더 읽을거리
- [Label Studio 문서: Webhooks (GitHub)](https://github.com/HumanSignal/label-studio/blob/develop/docs/source/guide/webhooks.md) — 설정·타임아웃.
- [Label Studio 문서: Webhook event reference (GitHub)](https://github.com/HumanSignal/label-studio/blob/develop/docs/source/guide/webhook_reference.md) — 필드 표.
- [Label Studio 문서: Create an ML backend (GitHub)](https://github.com/HumanSignal/label-studio/blob/develop/docs/source/guide/ml_create.md) — 자동 웹훅과 fit.
