# TTL로 인한 null 비율 일치

> TTL(유효 기간) 때문에 오래된 특징 값이 "없음"으로 처리되는 비율이, 학습 데이터와 서빙 요청에서 같은 수준인지 점검하는 일. 다르면 모델은 서빙에서 처음 보는 결측 패턴을 만난다.

## 쉽게 말하면
시험 연습 때는 문제지에 빈칸이 거의 없었는데 실전 시험지는 빈칸이 20%라면 점수가 흔들린다. 특징의 결측(null)이 학습과 서빙에서 다른 비율로 생기면 같은 일이 벌어진다.

## 자세히
- **왜 생기나**: TTL이 짧으면 값이 범위를 벗어나 null이 된다. Feast 문서(2026-12 열람)에서 시점 조인은 TTL보다 오래된 특징 행을 붙이지 않고, 온라인에서는 오래된 값도 돌려주되 `OUTSIDE_MAX_AGE`로 표시한다. 즉 같은 TTL이라도 조회 방식(오프라인 조인 vs 온라인 조회)에 따라 null이 되는 값의 비율이 다를 수 있다. 오프라인은 사건 시점마다 값이 갱신 직후일 확률이 높고, 서빙은 갱신이 밀리거나 일부 엔티티가 오래 갱신되지 않는 현실을 반영하기 때문이다(일반 설명).
- **점검 지표**: 특징별 null 비율(학습 vs 서빙), 상태별 비율(PRESENT·OUTSIDE_MAX_AGE·NOT_FOUND), 엔티티 그룹별 null 비율(신규 사용자, 비활성 사용자).
- **도구로 점검**: TFDV 스키마는 특징마다 `presence.min_fraction`(예: 예제에서 `tfdv.get_feature(schema,'payment_type').presence.min_fraction = 0.5`)으로 "최소 몇 %는 값이 있어야 한다"를 선언하고 `validate_statistics`가 위반을 이상으로 보고한다. 서빙 통계를 학습 스키마로 검증하면 서빙에서 null이 갑자기 늘어난 특징이 잡힌다.
- **원인 가르기**: ① 신선도 문제(적재 지연, [특징 신선도 SLA](#feature-freshness-sla)) ② TTL이 갱신 주기보다 짧음 ③ 엔티티 키 불일치 ④ 신규 엔티티(원래 값 없음).
- **대응**: TTL을 갱신 주기에 맞춰 조정하거나([룩백 윈도우](#lookback-window)), 학습 데이터에도 서빙과 같은 TTL·결측 규칙을 적용하고, 결측 표시 특징(`is_missing`)을 추가해 모델이 결측을 구분하게 한다. 임의로 학습 쪽 null을 지우지 않는다.
- **주의**: 학습 null 비율을 서빙에 맞춰 일부러 높이는 방식은 실제 서빙 지연 문제를 가릴 수 있어 원인을 먼저 고친다.

## 그림으로 보기
```mermaid
flowchart TD
A["학습 데이터 null 비율"] --> C{"비율 차이"}
B["서빙 요청 null 비율"] --> C
C -->|"작음"| D["정상"]
C -->|"큼"| E["원인 분리"]
E --> F["신선도·적재 지연"]
E --> G["TTL이 너무 짧음"]
E --> H["엔티티 키 불일치"]
```

## 예시
- `credit_score_90d` 특징: 학습 null 2%, 서빙 null 18%. 서빙 상태 분포에서 `OUTSIDE_MAX_AGE`가 16%로 나오면 적재 지연이거나 TTL이 월 1회 갱신 주기보다 짧다는 뜻이므로 TTL을 40일로 늘리고 적재 주기를 점검한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| null 비율 일치 | 결측 빈도가 학습·서빙에서 같은가 |
| [skew 임계값 조정](#skew-threshold-tuning) | 값 분포 차이의 경보선 |
| 결측 대치 | null을 채우는 방법 |
| [온라인 저장소 만료](#online-store-ttl-expiry) | 기한이 지난 값이 삭제되어 null이 되는 원인 중 하나 |

## 더 읽을거리
- [Feast: Point-in-time joins](https://docs.feast.dev/getting-started/concepts/point-in-time-joins) — TTL을 벗어난 행은 조인되지 않는 규칙
- [Feast: Feature view](https://docs.feast.dev/getting-started/concepts/feature-view) — 온라인 `OUTSIDE_MAX_AGE` 표시
- [TFDV: Get started](https://www.tensorflow.org/tfx/data_validation/get_started) — 스키마의 presence 조건과 서빙 통계 검증
