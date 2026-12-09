# 배치 지연과 낡음

> 하루 한 번(또는 몇 시간마다) 도는 배치 작업으로 만든 데이터는 다음 배치가 돌기 전까지 점점 낡는다. 배치 주기와 적재 지연이 합쳐진 만큼 서빙 값은 "묵은" 상태가 된다.

## 쉽게 말하면
신문은 아침에 한 번 배달된다. 오후 3시에 읽는 신문은 이미 9시간 전 소식이다. 배치로 만든 특징도 마지막 배치 시각으로부터 시간이 지날수록 낡은 정보가 된다.

## 자세히
- **낡음의 구성(일반 정리)**: `최대 데이터 나이 ≈ 배치 주기 + 배치 처리 시간 + 원천 지연(+ 적재·배포 시간)`. 하루 한 번 배치(주기 24시간)에 처리 2시간, 원천 지연 6시간이면 최악의 경우 서빙 값이 약 32시간 전 사건을 반영한다. 평균은 대략 주기의 절반을 더한 값이다. 사건 시각과 적재 시각의 구분은 [사건 시각 vs 적재 시각](#event-time-vs-ingestion-time)과 [원천 지연](#source-delay) 참고.
- **Feast의 적재 방식(문서 2026-12 열람)**: materialization은 배치 소스에서 온라인 저장소로 데이터를 적재하며, Feast가 스스로 스케줄하지 않고 cron·Airflow 같은 도구가 돌린다. 예시 Airflow 작업은 늦게 도착하는 데이터를 위해 시작 시각을 1시간 겹치게 한다([특징 materialization](#feature-materialization)). 적재 간격이 길수록 온라인 값이 낡는다.
- **Tecton의 배치 특징 만료(문서 2026-12 열람)**: 배치 특징 뷰는 벽시계 시간이 아니라 **다음 증분 배치 적재가 끝날 때** 값이 만료되어, 파이프라인 지연이 서빙 품질을 떨어뜨리지 않게 한다. TTL을 정하면 그만큼 지나 null이 된다([갱신 주기별 TTL 선택](#ttl-choice-by-update-cycle)).
- **조용한 실패(Rules of ML 규칙 10)**: ML 시스템은 적응하기 때문에 성능이 서서히 떨어진다. 문서의 예로 6개월 낡은 표를 새로 고쳤더니 설치율이 2% 올랐다. 배치가 멈춰도 눈에 띄는 오류 없이 낡은 값이 계속 쓰일 수 있다.
- **완화 방법(일반 정리)**: ① 배치 주기를 단축(시간 단위) ② 증분 처리·스트리밍으로 전환([스트리밍 특징 push](#streaming-feature-push)) ③ 낡음에 민감한 특징만 실시간으로, 나머지는 배치로 혼합 ④ 데이터 나이를 로그와 지표로 남겨 SLA 감시([특징 신선도 SLA](#feature-freshness-sla)) ⑤ 모델이 "데이터 나이"를 입력으로 받도록 하거나 낡은 값에 폴백.
- **트레이드오프**: 주기를 줄이면 신선하지만 비용·복잡도가 늘어난다. 특징별로 의미 수명을 따져 필요한 곳에만 투자한다.

## 그림으로 보기
```mermaid
sequenceDiagram
participant S as 원천 이벤트
participant B as 배치 작업 매일 02:00
participant O as 온라인 저장소
S->>S: 12/3 15:00 사건 발생
Note over S,B: 다음 배치까지 대기
B->>O: 12/4 02:00 적재 처리 2시간
Note over S,O: 이 사건이 서빙에 반영되기까지 약 13시간
```

## 예시
- 사용자 "최근 24시간 구매 수" 특징을 매일 새벽 배치로 만들면 저녁 8시 추천에서는 사실상 어제 새벽 기준 값이다. 이 특징을 15분 주기 증분 배치 또는 스트림 집계로 바꾸면 낡음이 15분 안팎으로 줄어든다(예시).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 배치 낡음 | 주기·지연으로 생기는 데이터 나이 |
| 스트리밍 | 이벤트 도착 즉시 갱신(낡음 작음, 복잡도 큼) |
| [원천 지연](#source-delay) | 사건이 원천에 도착하기까지의 지연(낡음의 한 구성) |
| [특징 신선도 SLA](#feature-freshness-sla) | 허용 낡음의 약속 |

## 더 읽을거리
- [Feast: Running Feast in production](https://docs.feast.dev/how-to-guides/running-feast-in-production) — materialization 스케줄과 겹침 구간
- [Tecton: The ttl parameter in Feature Views](https://tecton-docs.pages.dev/docs/defining-features/feature-views/the-ttl-parameter-in-feature-views) — 배치 특징 값의 만료 방식
- [Rules of Machine Learning](https://developers.google.com/machine-learning/guides/rules-of-ml) — 규칙 10 조용한 실패
