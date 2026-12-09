# 룩백 윈도우

> 시점 조인(point-in-time join)에서 "예측 시점으로부터 최대 얼마나 과거의 특징 값까지 붙여 줄지"를 정하는 기간. 너무 오래된 값이 최신인 척 붙는 것을 막는다.

## 쉽게 말하면
냉장고에서 우유를 꺼낼 때 "2주 안에 산 것만 마신다"는 규칙을 두는 것과 같다. 가장 최근에 산 우유가 석 달 전이라면 그건 "없음"으로 취급하는 편이 안전하다. 오래된 정보를 마치 신선한 정보처럼 쓰면 모델이 엉뚱한 것을 배운다.

## 자세히
- **Feast의 TTL**: Feast 문서(2026-12 열람)에 따르면 시점 조인은 각 엔티티 행의 타임스탬프에서 거꾸로 훑어 맞는 특징 값을 찾는다. **TTL은 쿼리를 실행한 시각이 아니라 각 엔티티 행의 시각 기준**의 룩백 한도이며, TTL보다 오래된 특징 행은 조인되지 않는다.
- **제외되는 경우(문서 예시)**: ① 엔티티 행이 모든 특징 행보다 앞서 있어 붙일 값이 없음 ② 특징 행이 사건보다 11시간 전이고 TTL이 2시간이라 범위를 벗어남.
- **Azure ML의 표현(Microsoft Learn 2026-10 갱신 문서)**: 관측 시각 `t`에 대해 `[t − temporal_join_lookback, t − source_delay]` 구간에서 가장 최근 값을 붙인다. 룩백 기본값은 무한대이며, `source_delay`보다 크게 잡지 않으면 빈 결과가 나온다. 너무 이른 값은 조인 성능을 떨어뜨리고 낡은 값이 된다는 설명이 있다.
- **온라인과의 대응**: feature view의 TTL은 온라인 조회에서 오래된 값을 `OUTSIDE_MAX_AGE`로 표시하는 데도 쓰인다. 학습의 룩백과 서빙의 신선도 기준을 **같은 값**으로 맞추면 [학습-서빙 불일치](#training-serving-skew)가 줄어든다(일반 설명).
- **정하는 법(일반 실무)**: 특징이 갱신되는 주기의 몇 배로 정한다. 하루 한 번 갱신되는 특징은 룩백을 1~2일로, 실시간 특징은 분~시간으로 둔다. 너무 짧으면 결측이 늘고, 너무 길면 낡은 값이 섞인다. 결측 비율과 모델 성능을 룩백 후보별로 비교해 고른다.
- **결측 처리**: 룩백 안에 값이 없을 때 NULL로 둘지, 기본값을 쓸지, "값 없음" 표시 특징을 추가할지 정해 서빙과 같게 한다.
- **다른 도구**: SQL ASOF 조인에는 룩백이 내장돼 있지 않으므로 `AND l.pred_time - s.updated_at <= INTERVAL '2 hours'` 같은 조건을 직접 덧붙인다([ASOF 조인 SQL](#asof-join-sql)).

## 그림으로 보기
```mermaid
flowchart LR
A["예측 시각 t"] --> B["t로부터 거꾸로 탐색"]
B --> C{"TTL 안에 값 있나"}
C -->|"있음"| D["가장 최근 값 붙임"]
C -->|"없음"| E["NULL 또는 기본값"]
```

## 예시
- TTL 2시간: 오후 3시 예측에 오후 2시 갱신 값은 붙고, 오전 4시 갱신 값(11시간 전)은 붙지 않는다. 사용자 신용 점수처럼 월 1회 갱신되는 특징은 TTL 40일처럼 갱신 주기에 맞춘다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 룩백 윈도우(TTL) | 과거로 얼마나 거슬러 볼지 한도 |
| [포인트 인 타임 조인](#point-in-time-join) | 예측 이후 값을 못 쓰게 하는 규칙 |
| 집계 윈도우 | 최근 N일 합계처럼 값을 계산하는 기간 |
| [원천 지연](#source-delay) | 데이터가 늦게 도착하는 정도 |

## 더 읽을거리
- [Feast: Point-in-time joins](https://docs.feast.dev/getting-started/concepts/point-in-time-joins) — TTL을 룩백 한도로 쓰는 방식과 제외 예시
- [Azure ML: Offline feature retrieval using a point-in-time join](https://learn.microsoft.com/en-us/azure/machine-learning/offline-retrieval-point-in-time-join-concepts) — 룩백·원천 지연 구간식
- [Feast: Feature view](https://docs.feast.dev/getting-started/concepts/feature-view) — TTL과 OUTSIDE_MAX_AGE
