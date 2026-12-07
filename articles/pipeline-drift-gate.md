# 파이프라인 드리프트 게이트

> 학습 파이프라인 중간에서 데이터 검증을 돌려, 이상(드리프트 등)이 감지되면 다음 단계(학습)로 넘어가지 않게 막는 관문.

## 쉽게 말하면
공장에서 원료 검사를 통과해야 생산 라인이 돌듯, 데이터가 검사를 통과해야만 모델을 학습한다. 불량 원료로 만든 제품(모델)을 나중에 회수하는 것보다 입구에서 막는 게 싸다.

## 자세히
- **검증 단계**: TFDV는 통계를 만들고(`generate_statistics_from_tfrecord`), 스키마로 이상을 찾고(`validate_statistics`), 학습-서빙 skew와 날짜 간 drift를 비교기로 감지한다. 결과는 `Anomalies` 프로토콜 버퍼(TensorFlow 문서).
- **게이트 설계**(해석): 이상 목록이 비어 있지 않으면 학습 단계를 건너뛰거나 실패 처리하고 알림을 보낸다. 이상이 의도된 변화라면 스키마를 갱신(예: `tfdv.get_domain(schema, 'payment_type').value.append('Prcard')`)하고, 실제 데이터 오류면 데이터를 고친 뒤 학습한다(문서 서술).
- **스키마 환경**: 학습엔 있지만 서빙엔 없는 특징(예: 라벨 `tips`)은 환경(TRAINING/SERVING)을 구분해 불필요한 경보를 막는다(문서).
- **간단 구현 예**(일반적 코드 패턴):
```python
anoms = tfdv.validate_statistics(stats, schema, previous_statistics=prev)
if anoms.anomaly_info:          # 이상이 하나라도 있으면
    raise RuntimeError("데이터 검증 실패: 학습 중단")
```
- **주의**(해석): 경보가 너무 잦으면 게이트가 무시된다. 임계값을 현실적으로 두고, 심각도별로 "차단/경고"를 나눈다. [고정 기준 대 직전 비교](#baseline-vs-rolling-comparison)도 함께 고려한다.
- 위 코드는 TFDV 문서의 API를 바탕으로 한 설명이며 이 루틴에서 TFDV를 설치·실행하지는 않았다.

## 그림으로 보기
```mermaid
flowchart LR
    D["새 데이터"] --> S["통계 생성"] --> V["스키마·drift 검증"] --> G{"이상 없음?"}
    G -->|예| T["학습"]
    G -->|아니오| X["중단·알림"]
```

```mermaid
flowchart TB
    A["이상 발견"] --> Q{"의도된 변화?"}
    Q -->|예| U["스키마 갱신"]
    Q -->|아니오| F["데이터 수정"]
```

## 예시
- 매일 밤 재학습 파이프라인: 데이터 적재 → 검증 게이트 → 학습 → 평가 → 배포.
- 새 카테고리 값(`Prcard`)이 1% 미만 등장했을 때 알림 후 사람이 스키마 반영 여부 결정.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 드리프트 게이트 | 학습 전 데이터 검사 관문 |
| 모델 모니터링 | 배포 후 성능 감시 |
| [TFDV drift 비교기](#tfdv-drift-comparator) | 게이트가 쓰는 비교 도구 |
| CI 테스트 | 코드 검증, 이쪽은 데이터 검증 |

## 더 읽을거리
- [Get started with TensorFlow Data Validation](https://www.tensorflow.org/tfx/data_validation/get_started) — 검증 API와 이상 처리
