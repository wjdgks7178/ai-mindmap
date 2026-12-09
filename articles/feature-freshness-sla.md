# 특징 신선도 SLA

> 서빙에서 쓰는 특징 값이 "최대 얼마나 오래된 것까지 허용하는지"를 특징(또는 특징 묶음)별로 정해 약속하고, 어기면 경보하는 서비스 수준 목표.

## 쉽게 말하면
식당이 "재료는 당일 입고분만 쓴다"고 약속하는 것과 같다. 약속이 있으면 어제 재료가 섞이는 순간 알아챌 수 있다. 약속이 없으면 맛이 이상해진 뒤에야 이유를 찾는다.

## 자세히
- **측정**: RisingWave 블로그(2026-12 열람) 예: 특징 작업이 끝날 때마다 `computed_at`을 로그에 남기고, 특징 묶음별 `staleness = now − max(computed_at)`(초)를 계산한다. 특징별 `sla_seconds`와 비교해 `breach = staleness − sla_seconds`를 낸다. 노출 지표 예: `feature_staleness_seconds`, `feature_sla_breach_seconds`.
- **용도별 기준 예시(해당 글의 제안, 정답 아님)**: 사기 탐지 주의 30초·낡음 120초, 추천 랭킹 5분·15분, 신용 점수 30분·2시간, 이탈 예측 4시간·24시간. 사기 탐지에서는 10분 늦은 속도(velocity) 특징이 0으로 읽혀 점수가 눌린다는 예가 있다.
- **경보 설계(같은 글)**: SLA의 2배에서 경고(Slack), 5배가 5분 지속되면 호출(PagerDuty). 업스트림 Kafka 지연 경보가 울리는 동안은 신선도 경보를 억제하고 원천별로 묶는다.
- **Feast의 함정(OneUptime 글)**: materialization 작업이 정상 종료해도 온라인 값은 낡을 수 있다(해당 구간에 새 행이 없음, 워터마크가 늦은 데이터를 지나침, 일부 feature view만 실행, 서빙이 다른 레지스트리를 읽음). 또 `feast_feature_freshness_seconds`는 이름과 달리 레지스트리의 마지막 materialization 종료 시각에서 계산되며 온라인 값의 이벤트 시각이 아니다. 지표가 없는 feature view는 시계열이 아예 안 나오므로 "시리즈 없음" 경보도 필요하다.
- **층층이 점검**: 원천 워터마크 → 작업 증거(상태·행 수·최대 이벤트 시각) → 레지스트리·Feast 지표 → 알려진 엔티티 카나리 읽기 → 실제 엔티티 표본 신선도·결측률 → SDK와 서빙 서버 비교 → 경계별 지연 보고.
- **서빙에서 강제할지**: 경보만 할지, 낡은 값이면 기본값·폴백을 쓸지 정한다. 낡은 값 사용 정책은 [룩백 윈도우](#lookback-window)·TTL 설정과 일관되게 맞춘다.

## 그림으로 보기
```mermaid
flowchart LR
A["특징 작업 완료 computed_at"] --> B["staleness = now − max"]
C["특징별 SLA 초"] --> D{"staleness > SLA"}
B --> D
D -->|"아니오"| E["정상"]
D -->|"2배 초과"| F["Slack 경고"]
D -->|"5배 5분 지속"| G["호출 알림"]
H["카나리 읽기"] --> D
```

## 예시
- 추천 랭킹 특징 SLA 5분: 마지막 갱신 후 12분이 지나면 `breach=7분`이 되어 경고 임계(2×=10분)를 넘어 Slack 알림. 서빙은 5분 넘은 값 대신 기본값을 쓰도록 폴백 정책을 둔다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 신선도 SLA | 허용 최대 나이 약속 |
| [온라인 저장소 만료](#online-store-ttl-expiry) | 기한이 되면 값을 지우는 메커니즘 |
| [특징 materialization](#feature-materialization) | 적재 작업 자체 |
| 지연(latency) | 요청 처리 시간. 신선도는 데이터의 나이 |

## 더 읽을거리
- [RisingWave: Feature pipeline observability](https://risingwave.com/blog/feature-pipeline-observability-freshness-monitoring/) — 신선도 계산, SLA 표, 경보 규칙(벤더 블로그, 수치는 예시)
- [OneUptime: Detect silent Feast materialization failures](https://oneuptime.com/blog/post/2026-08-15-feast-materialization-failure-detection/view) — 조용한 실패와 7단계 점검
