# 누락 열 이상(SCHEMA_MISSING_COLUMN)

> `SCHEMA_MISSING_COLUMN`은 **스키마에는 있는 열인데 데이터 통계에는 그 열이 전혀 없을 때** TFDV가 올리는 이상이다. 상류 파이프라인이 열을 빠뜨렸거나 이름이 바뀌었을 수 있다는 신호다.

## 쉽게 말하면
식당 메뉴판(스키마)에는 "된장찌개"가 있는데 오늘 주방 재고 목록(데이터 통계)에는 된장도 두부도 아예 없다. 메뉴판이 낡았거나 재고를 잘못 적었거나 둘 중 하나다. 먼저 어느 쪽이 맞는지 가려야 한다.

## 자세히
(`anomalies.proto`의 정의와 TFDV 시작 문서를 직접 읽었다.)
- **정의(proto 주석)**: "There are no stats for a column at all" — 한 열에 대한 통계가 전혀 없음. 반대편은 `SCHEMA_NEW_COLUMN`("스키마에 없는 새 열").
- **원리(문서)**: `tfdv.validate_statistics(statistics, schema)`는 데이터셋 통계를 스키마와 대조한다. 스키마에 기대되는 특징이 통계에 없으면 이 이상이 난다.
- **환경으로 정상화하는 경우(문서)**: 학습에는 있고 서빙에는 없는 **라벨 열**은 이상으로 잡힌다. 이를 피하려면 스키마에 `default_environment`로 `TRAINING`·`SERVING`을 두고 해당 특징에 `not_in_environment`로 `SERVING`을 넣은 뒤 `environment='SERVING'`으로 검증한다. 문서 예시는 `tips` 특징을 라벨로 쓰는 경우다.
- **원인 후보(일반 원칙)**: ① 상류가 열을 제거·이름 변경([열 이름 변경의 쌍 신호](#column-rename-pair-signal)) ② 파싱 오류로 열이 통째로 비었음 ③ 환경(학습/서빙) 설정 누락 ④ 스키마가 낡음.
- **대응 판단**: 데이터가 틀렸으면 [원천에서 고치기](#fix-at-source), 스키마가 낡았으면 스키마에서 해당 특징을 제거·비활성화한다. 판단 틀은 [스키마 vs 데이터 고치기](#schema-vs-data-fix-decision) 글에 있다.

## 그림으로 보기
```mermaid
flowchart LR
  SC["스키마: 열 A·B·C"] --> V["validate_statistics"]
  ST["통계: 열 A·B"] --> V
  V --> AN["SCHEMA_MISSING_COLUMN: C"]
```
```mermaid
flowchart TD
  M["누락 열 이상"] --> Q{"의도된 부재?"}
  Q -- "예: 서빙에 없는 라벨" --> E["환경 설정으로 정상화"]
  Q -- 아니오 --> F{"원인?"}
  F --> F1["상류 결함 → 원천 수정"]
  F --> F2["낡은 스키마 → 스키마 수정"]
```

## 예시
```python
schema.default_environment.append("TRAINING")
schema.default_environment.append("SERVING")
tfdv.get_feature(schema, "tips").not_in_environment.append("SERVING")
anoms = tfdv.validate_statistics(serving_stats, schema, environment="SERVING")
```
- 위 설정이 없으면 서빙 통계에 `tips`가 없으므로 누락 열 이상이 난다(문서 예시와 같은 상황).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| `SCHEMA_MISSING_COLUMN` | 스키마엔 있고 데이터엔 없음 |
| [`SCHEMA_NEW_COLUMN`](#schema-new-column-anomaly) | 데이터엔 있고 스키마엔 없음 |
| [`FEATURE_TYPE_NOT_PRESENT`](#anomalies-proto-type-list) | 열은 있지만 특정 예제에 값이 없음 |
| [라벨 열 처리](#label-column-handling) | 환경으로 학습/서빙 차이를 표현 |

## 더 읽을거리
- [Get started with TFDV — 스키마 환경](https://www.tensorflow.org/tfx/data_validation/get_started) — 환경 설정 예시(직접 읽음)
- [anomalies.proto](https://github.com/tensorflow/metadata/blob/master/tensorflow_metadata/proto/v0/anomalies.proto) — 유형 정의(직접 읽음)
