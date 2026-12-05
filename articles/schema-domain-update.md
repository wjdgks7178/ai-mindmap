# 스키마 도메인 갱신

> TFDV가 "스키마에 없는 값이 나타났다"는 이상을 보고했을 때, **그 값이 정상적인 새 값이면 스키마의 도메인에 추가하고, 진짜 오류면 데이터를 고친다.** 이 판단과 갱신 절차가 스키마 도메인 갱신이다.

## 쉽게 말하면
식당 주문 시스템의 결제 수단 목록에 "카드, 현금"만 있었는데 "프리페이드 카드"가 처음 들어왔다. 신규 결제 수단을 정식으로 도입했다면 목록에 추가하면 되고, 입력 실수나 오염된 데이터라면 목록은 그대로 두고 데이터를 고쳐야 한다. 무조건 목록에 넣으면 검사가 의미를 잃는다.

## 자세히
(출처: TensorFlow Data Validation "Get started" 문서를 열어 확인, 2026-12-05. 코드는 문서에서 옮겼고 직접 실행하지는 않았다.)
- **이상 메시지 예(문서)**: `payment_type  Unexpected string values  Examples contain values missing from the schema: Prcard (<1%).` — 스키마 도메인 밖의 값이 전체 값의 1% 미만으로 발견됐다는 뜻.
- **갱신 코드(문서)**: `tfdv.get_domain(schema, 'payment_type').value.append('Prcard')`. 기대된 값이면 이렇게 도메인에 더한다.
- **진짜 오류일 때(문서)**: 스키마가 아니라 *원천 데이터를 고친 뒤* 학습에 쓴다.
- **판단 절차(일반 지식)**: ① 값이 업무적으로 의미 있는 새 범주인가 ② 발생 시점과 업스트림 변경(새 결제 모듈 등)이 일치하는가 ③ 비율이 계속 늘고 있는가 ④ 오타·표기 차이(`Credit`/`credit`)는 정규화로 해결하는 게 맞는가.
- **갱신 후**: 스키마를 *버전 관리*하고 변경 이유를 남긴다. 새 값이 모델 입력 인코딩(원-핫 어휘 사전 등)에도 영향을 주므로 모델·전처리가 새 값을 처리하는지 확인해야 한다(일반 지식).
- **주의**: 이상이 나올 때마다 도메인에 추가하면 스키마가 "검증 기준"이 아니라 "관측 기록"이 되어 버린다. 사람의 검토 단계를 둔다([스키마 검토 체크리스트](#schema-review-checklist)).

## 그림으로 보기
```mermaid
flowchart TD
  A["이상: 스키마에 없는 값"] --> Q{"정상적인 새 값인가?"}
  Q -->|"예"| U["도메인에 추가 + 스키마 버전 기록"]
  Q -->|"아니오"| F["원천 데이터 수정"]
  U --> M["모델 어휘·전처리 영향 확인"]
```
```mermaid
flowchart LR
  S["스키마 = 검증 기준"] --> X["무조건 추가하면"]
  X --> Y["스키마 = 관측 기록 (검증 무력화)"]
```

## 예시
```python
anoms = tfdv.validate_statistics(new_stats, schema)
tfdv.display_anomalies(anoms)          # Prcard (<1%) 확인
# 업무 담당자가 신규 결제 수단임을 확인한 뒤에만:
tfdv.get_domain(schema, 'payment_type').value.append('Prcard')
tfdv.write_schema_text(schema, 'schema/schema.pbtxt')   # 버전 관리 대상
```

## 헷갈리는 것과 비교
| 상황 | 조치 |
|---|---|
| 의도된 신규 범주 | 도메인에 추가 |
| 오타·표기 차이 | 전처리에서 정규화 |
| 오염·장애 | 원천 데이터 수정 |
| [skew/drift](#skew-vs-schema-anomaly) | 분포 차이는 도메인 추가로 해결되지 않음 |

## 더 읽을거리
- [TFDV — Get started](https://www.tensorflow.org/tfx/data_validation/get_started) — 도메인 이상과 갱신 코드(열어 확인).
