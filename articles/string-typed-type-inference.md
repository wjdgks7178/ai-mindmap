# 문자열 입력의 타입 추론

> 문자열로 저장된 숫자·불리언 같은 값을 Deequ 프로파일러가 감지해 실제 데이터 타입을 추정하고, 필요하면 숫자로 변환해 통계를 계산하는 기능.

## 쉽게 말하면
엑셀에서 숫자가 "텍스트 형식"으로 저장돼 있으면 합계가 안 나온다. 프로파일러는 텍스트 열을 훑어 "이 열의 값은 사실 정수네"라고 알아채고 숫자로 바꿔 평균·최댓값을 구한다.

## 자세히
(Deequ 소스 `ColumnProfiler.scala`, `ColumnProfile.scala`, master, 2026-12-07에 읽음. 실행하지는 않았다.)
- **1차 훑기에서 타입 감지(소스)**: 컬럼이 문자열 타입이고 사용자가 미리 지정한 타입(`predefinedTypes`)이 없으면 `Completeness`, `ApproxCountDistinct`, **`DataType`(타입 감지)**, `MinLength`, `MaxLength` 분석기를 돌린다. 문자열이 아니거나 타입이 미리 정해져 있으면 `Completeness`와 `ApproxCountDistinct`만 한다.
- **타입 지정 우선**: 최종 타입은 `inferredTypes ++ knownTypes ++ predefinedTypes` 순으로 합쳐져 **미리 지정한 타입이 우선**한다. 즉 `setPredefinedTypes(Map(컬럼 -> 타입))`로 추론을 건너뛰고 직접 알려 줄 수 있다.
- **2차 훑기 전 형 변환(소스 `castNumericStringColumns`)**: 추론된 타입이 정수(Integral)면 `LongType`으로, 소수(Fractional)면 `DoubleType`으로 캐스팅한 뒤 숫자 통계를 계산한다. 그 외는 그대로 둔다. 따라서 "문자열 `"12"`가 가득한 컬럼"도 숫자 프로파일(`NumericColumnProfile`)을 얻는다.
- **결과 필드**: 프로파일의 `dataType`, `isDataTypeInferred`(추론 여부), `typeCounts`(타입별 개수). 추론된 것인지를 `isDataTypeInferred`로 구분한다.
- **주의**(해석): 문자열 컬럼에 숫자와 문자가 섞여 있으면 `typeCounts`로 비율을 보고 판단해야 한다. 추론 결과를 규칙(예: "정수 타입이어야 한다")으로 굳히기 전에 [결함의 정상화 위험](#defect-normalization-risk)을 고려해 사람이 확인한다.
- 연관: [NumericColumnProfile](#numeric-column-profile), [컬럼 프로파일](#column-profile).

## 그림으로 보기
```mermaid
flowchart LR
    S["문자열 컬럼"] --> D["DataType 분석: 정수·소수·불리언·문자열"] --> C["정수/소수면 숫자로 캐스팅"] --> N["숫자 통계 계산"]
```

```mermaid
flowchart TB
    P["predefinedTypes 지정"] --> X["추론 건너뜀, 지정값 사용"]
    Q["미지정 문자열"] --> I["타입 감지 실행"]
```

## 예시
- CSV를 문자열로 읽은 `age` 컬럼이 정수로 추론돼 평균 연령이 나온다.
- 일부 값이 `N/A`인 숫자 컬럼은 `typeCounts`에서 문자열 개수를 확인.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 타입 추론 | 값 모양으로 타입 추정 |
| 미리 지정한 타입 | 사용자가 확정, 우선 적용 |
| 스키마 타입 | 데이터프레임에 선언된 타입 |
| `isDataTypeInferred` | 추론으로 얻은 타입인지 표시 |

## 더 읽을거리
- [ColumnProfiler.scala](https://github.com/awslabs/deequ/blob/master/src/main/scala/com/amazon/deequ/profiles/ColumnProfiler.scala) — 1·2차 훑기와 캐스팅
- [ColumnProfile.scala](https://github.com/awslabs/deequ/blob/master/src/main/scala/com/amazon/deequ/profiles/ColumnProfile.scala) — 프로파일 필드
