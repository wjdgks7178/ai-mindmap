# 원천 지연(source delay)

> 사건이 실제로 일어난 시각과, 그 사건이 원천 테이블·스트림에 **도착해 기록된** 시각 사이의 시간차. 이 지연을 모르면 시점 조인(point-in-time join)이 "그때는 아직 몰랐던 정보"를 쓰게 된다.

## 쉽게 말하면
편지는 쓴 날과 받는 날이 다르다. 월요일에 부친 편지를 수요일에 받았다면, 월요일 시점의 나는 그 내용을 알 수 없었다. 모델도 마찬가지다. 월요일 예측에 수요일에야 도착한 데이터를 쓰면 시험지를 미리 본 셈이다.

## 자세히
- **두 시각**: 이벤트 시각(발생 시각)과 처리·도착 시각을 구분한다. Flink 문서(2026-12 열람)는 이벤트 시간을 장치가 기록한 사건 발생 시각, 처리 시간을 연산자 머신의 시계로 설명한다. 이벤트 시간 결과는 실행 시점과 무관해 재현 가능하고 과거 데이터 재분석이 가능하지만, 처리 시간은 지연이 낮은 대신 도착 순서에 따라 결과가 비결정적이다.
- **워터마크**: 시각 t의 워터마크는 "t까지는 대체로 다 왔다"는 신호다. 짧게 기다리면 빠르지만 불완전하고 오래 기다리면 완전하지만 느리다. `forBoundedOutOfOrderness(20초)`는 이벤트가 최대 20초까지 늦는다고 가정해 워터마크를 최신 시각보다 그만큼 뒤에 둔다.
- **허용 지연**: 기본은 0이라 늦은 이벤트는 버려진다. `allowedLateness`를 주면 창 상태를 더 보관해 늦은 이벤트를 다시 반영하고(late firing), 그보다 더 늦은 건 side output으로 따로 받을 수 있다.
- **ML에서의 뜻(일반 설명)**: 특징을 만들 때 "예측 시점에 이미 원천 테이블에 있던 행"만 쓰려면, 이벤트 시각이 아니라 **도착(적재) 시각**이 예측 시점 이전인 행으로 제한해야 한다. 원천 지연이 하루인 테이블은 어제 일어난 일이 오늘 오전에야 보이므로, 서빙에서 보이지 않던 값을 학습이 쓰면 누수가 생긴다.
- **Azure ML의 `source_delay`**: 시각 t의 사건이 t+x에 원천 테이블에 도착하면 x가 원천 지연이다. 학습에서 지연을 무시하면 가까운 과거 값을 쓰지만 서빙은 최소 x만큼 늦은 값만 쓰므로 점수가 떨어진다. 그래서 시점 조인은 `t − source_delay`까지의 값만 허용한다(기본값 0, Microsoft Learn).
- **측정**: `적재 시각 − 이벤트 시각`의 분포(p50, p99)를 원천별로 잰다. 이 값이 시점 조인의 "안전 마진"과 materialization 주기를 정하는 근거다.
- **주의**: 지연이 일정하지 않으면(장애 후 한꺼번에 도착) 평균보다 꼬리(p99)가 중요하다.

## 그림으로 보기
```mermaid
sequenceDiagram
participant E as 사건 발생
participant S as 원천 테이블 적재
participant P as 예측 시점
E->>S: 지연 d 후 도착
Note over E,S: 원천 지연 d = 적재 시각 − 이벤트 시각
P->>S: 예측 시점에 이미 적재된 행만 사용
Note over P: 적재 시각이 예측 이후면 사용 금지
```

## 예시
- 카드 결제 승인 테이블이 평균 6시간 늦게 적재된다면, 오전 9시 예측에 오전 5시 결제는 쓸 수 없을 수 있다. 학습 데이터도 같은 규칙(적재 시각 ≤ 예측 시각)으로 만들어야 서빙과 일치한다.
- Flink에서는 `forBoundedOutOfOrderness(Duration.ofSeconds(20))`와 `allowedLateness(10초)`로 지연 허용 범위를 코드로 선언한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 원천 지연 | 발생~적재 시차 |
| [포인트 인 타임 조인](#point-in-time-join) | 예측 시점 기준으로 값을 붙이는 방법 |
| 워터마크 | 스트림 처리에서 "여기까지 왔다"는 진행 신호 |
| 지연 정답 조인 창 | 정답(레이블)이 늦게 오는 문제([지연 정답 조인 창](#delayed-label-join-window)) |

## 더 읽을거리
- [Azure ML: point-in-time join](https://learn.microsoft.com/en-us/azure/machine-learning/offline-retrieval-point-in-time-join-concepts) — `source_delay` 정의와 누수 설명
- [Apache Flink: Streaming Analytics](https://nightlies.apache.org/flink/flink-docs-master/docs/learn-flink/streaming_analytics/) — 이벤트 시간, 워터마크, 허용 지연, side output
