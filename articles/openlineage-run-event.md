# OpenLineage RunEvent

> OpenLineage에서 작업(Job)의 한 번 실행(Run)이 시작·종료될 때 보내는 이벤트. "어떤 작업이, 언제, 어떤 입력 데이터셋을 읽어 어떤 출력 데이터셋을 만들었나"를 한 줄 JSON으로 알린다.

## 쉽게 말하면
택배 기사가 물건을 받을 때와 배달을 마칠 때 각각 "출발했음", "완료"라고 앱에 찍는다. RunEvent가 이 "출발·완료 알림"이다. 알림들이 쌓이면 데이터가 어디서 어디로 흘렀는지 지도가 만들어진다.

## 자세히
OpenLineage 공식 문서(object model, run cycle, examples; 2026-12 열람)에서 확인했다.
- **객체**: **Job**은 데이터셋을 소비·생산하는 작업(네임스페이스 안에서 이름이 유일), **Run**은 Job의 한 번 실행이며 클라이언트가 만든 UUID `runId`로 식별한다(UUIDv7 권장), **Dataset**은 테이블·객체 같은 데이터 모음이다. **RunEvent**는 작업 시작·종료처럼 중요한 일이 생길 때 보내며 이벤트마다 시각이 있다. 이 밖에 실행과 무관한 정적 메타데이터용 `JobEvent`, `DatasetEvent`도 있다.
- **이벤트 유형(run cycle)**: `START`(작업 시작), `RUNNING`(실행 중 추가 정보), `COMPLETE`(정상 종료), `ABORT`(비정상 중단), `FAIL`(실패), `OTHER`(표준 주기 밖의 추가 메타데이터).
- **순서 규칙**: 한 실행의 이벤트는 **누적적**이다. `COMPLETE`, `ABORT`, `FAIL`은 **종료 상태**라 그 뒤에는 같은 실행의 이벤트를 보내지 않는다. `OTHER`는 종료 전이면 언제든(START 이전도) 보낼 수 있다(예: 자원을 기다리는 실행의 메타데이터). 배치 실행은 보통 START 뒤 COMPLETE·FAIL·ABORT이고 RUNNING은 선택이다.
- **예시(문서의 단순 예)**:
```json
{"eventType":"START","eventTime":"2020-12-28T19:52:00.001+10:00",
 "run":{"runId":"d46e465b-d358-4d32-83d4-df660ff614dd"},
 "job":{"namespace":"workshop","name":"process_taxes"},
 "inputs":[{"namespace":"postgres://workshop-db:None","name":"workshop.public.taxes"}],
 "producer":"https://github.com/OpenLineage/OpenLineage/blob/v1-0-0/client"}
```
  같은 `runId`로 `COMPLETE` 이벤트에 `outputs`(`workshop.public.unpaid_taxes`)를 담아 보낸다. 문서의 단순 예에는 최상위 `schemaURL`이 없고 `_schemaURL`은 facet 안에 나온다.
- **facet**: Job·Run·Dataset의 메타데이터를 확장하는 조각이다(예: 입력의 `dataQualityMetrics`, 출력의 `outputStatistics`). → [OpenLineage facet](#openlineage-facets)
- **AI 파이프라인에서**: 학습 작업이 START·COMPLETE 이벤트로 "어떤 데이터셋 버전을 읽어 어떤 모델 아티팩트를 만들었는지"를 남기면 문제 발생 시 영향 범위를 추적할 수 있다(일반 활용).

## 그림으로 보기
```mermaid
sequenceDiagram
participant J as 작업 실행
participant L as 계보 서버
J->>L: START 입력 데이터셋
J-->>L: RUNNING 선택 사항
J->>L: COMPLETE 출력 데이터셋
Note over J,L: COMPLETE ABORT FAIL 이후에는 같은 run 이벤트 없음
```

## 예시
- 일일 특징 생성 작업 `build_features`가 `raw.events`를 읽고 `features.daily`를 쓴다. START(입력 표시) → COMPLETE(출력 표시)가 같은 `runId`로 도착해 계보 그래프에 `raw.events → build_features → features.daily` 간선이 생긴다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| RunEvent | 실행 한 번의 상태 변화 알림 |
| JobEvent·DatasetEvent | 실행과 무관한 정적 메타데이터 |
| [facet](#openlineage-facets) | 이벤트에 붙이는 확장 메타데이터 |
| 로그 | 자유 형식 텍스트(구조화된 계보가 아님) |

## 더 읽을거리
- [OpenLineage: Object Model](https://openlineage.io/docs/spec/object-model/) — Job·Run·Dataset·RunEvent
- [OpenLineage: Run Cycle](https://openlineage.io/docs/spec/run-cycle/) — 이벤트 유형과 순서 규칙
- [OpenLineage: Example Lineage Events](https://openlineage.io/docs/spec/examples/) — START·COMPLETE 예시
