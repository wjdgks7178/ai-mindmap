# skew와 스키마 이상의 구분

> TFDV의 두 검사는 **보는 것이 다르다.** *스키마 이상*은 통계가 스키마(타입·도메인·존재 비율)를 어기는지, *skew*는 두 데이터셋의 **분포가 서로 얼마나 다른지**를 본다. 스키마에 문제가 없어도 분포는 크게 어긋날 수 있다.

## 쉽게 말하면
출입국 검사에서 여권이 위조인지(스키마 이상)와, 입국자 구성이 작년과 갑자기 달라졌는지(skew·드리프트)는 완전히 별개의 질문이다. 여권이 모두 진짜여도 구성이 이상하게 쏠리면 별도로 알아채야 한다.

## 자세히
(출처: TensorFlow Data Validation "Get started" 문서를 열어 확인, 2026-12-05. 직접 실행은 하지 않았다.)
- **스키마 검사**: `tfdv.validate_statistics(statistics=other_stats, schema=schema)`. 문서 예: `payment_type`에 스키마 밖 값 `Prcard`가 1% 미만 있으면 "Unexpected string values — Examples contain values missing from the schema: Prcard (<1%)". 스키마는 *특성 존재, 타입, 값 개수, 존재 비율, 도메인*을 기술한다.
- **skew 검사**: `serving_statistics=`를 추가로 넘기고 스키마의 `skew_comparator`(L-infinity 또는 Jensen-Shannon 임계값)로 학습-서빙 **분포 차이**를 본다.
- **drift 검사**: `previous_statistics=`로 날짜 간 분포 차이를 본다.
- **같은 점과 다른 점**: 셋 다 결과가 `Anomalies` 프로토콜 버퍼이지만, 스키마 검사는 *규칙 위반*(고정된 기대), skew/drift는 *비교 기반*(상대적 차이)이다.
- **서로 가릴 수 있다**: 값이 스키마 도메인 안에 있어도 비율이 크게 바뀌면 스키마 검사는 통과하고 skew만 걸린다. 반대로 분포는 비슷해도 새 문자열이 1건 들어오면 스키마 이상만 걸린다.
- **스키마는 비교적 정적**: 문서에 따르면 스키마는 거의 고정이어서 여러 데이터셋이 같은 스키마를 따를 수 있고, 통계는 데이터셋마다 달라진다. 그래서 스키마는 규칙, 통계는 비교 재료로 역할이 나뉜다.
- **조치 차이**: 스키마 이상이 예상된 변화면 스키마를 갱신하고(`get_domain(...).value.append('Prcard')`), 진짜 오류면 데이터를 고친다. skew는 모델 성능에 직접 영향을 줄 수 있어 조사가 필요하다(문서 설명).

## 그림으로 보기
```mermaid
flowchart TD
  D["새 데이터 통계"] --> S{"스키마와 대조"}
  S -->|"타입·도메인·존재 비율 위반"| A["스키마 이상"]
  D --> K{"기준 통계와 분포 비교"}
  K -->|"서빙 vs 학습 임계값 초과"| SK["skew"]
  K -->|"어제 vs 오늘 임계값 초과"| DR["drift"]
```
```mermaid
flowchart LR
  R["규칙 위반 (고정 기대)"] --- SA["스키마 이상"]
  C["상대적 차이 (비교 기준)"] --- SD["skew·drift"]
```

## 예시
| 상황 | 스키마 검사 | skew 검사 |
|---|---|---|
| 새 결제 수단 `Prcard`가 0.5% 등장 | **이상** | 정상(분포 차이 작음) |
| `Cash` 비율이 20%에서 45%로 증가(도메인 안의 값) | 정상 | **이상** |
| 두 가지 모두 | 이상 | 이상 |

## 헷갈리는 것과 비교
| 개념 | 비교 대상 | 인자 |
|---|---|---|
| 스키마 이상 | 스키마 vs 통계 | (기본) |
| [skew](#tfdv-skew-comparator) | 학습 vs 서빙 | `serving_statistics` |
| [drift](#tfdv-drift-comparator) | 이전 vs 현재 | `previous_statistics` |

## 더 읽을거리
- [TFDV — Get started](https://www.tensorflow.org/tfx/data_validation/get_started) — 스키마 검사와 skew·drift 검사 절(열어 확인).
