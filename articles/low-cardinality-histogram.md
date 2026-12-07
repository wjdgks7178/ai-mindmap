# 저카디널리티 히스토그램

> 서로 다른 값이 적은(저카디널리티) 컬럼에 대해서만 값별 빈도 분포(히스토그램)를 계산하는 Deequ 프로파일러의 동작. 기본 기준은 고유값 약 120개 미만.

## 쉽게 말하면
설문의 "성별" 열은 값이 몇 개뿐이라 "남 몇 명, 여 몇 명"을 바로 셀 수 있지만, "주민번호" 열은 값이 전부 달라 빈도표를 만들 의미가 없다. 값이 적은 열만 빈도표를 만든다.

## 자세히
(Deequ 소스 `ColumnProfiler.scala`, master, 2026-12-07에 읽음. 실행하지 않음.)
- **세 번째 훑기(소스 주석)**: "고유값(근사)이 `lowCardinalityHistogramThreshold`보다 적은 모든 컬럼의 히스토그램을 계산한다."
- **기본 기준**: `DEFAULT_CARDINALITY_THRESHOLD = 120`. `ColumnProfiler.profile(...)`의 매개변수 `lowCardinalityHistogramThreshold`로 바꿀 수 있고, `ConstraintSuggestionRunBuilder`에는 `withLowCardinalityHistogramThreshold(Int)`가 있다.
- **고유값 수는 근사**: 1차 훑기에서 `ApproxCountDistinct`로 추정한 값을 기준으로 삼는다(그래서 "approx."). 정확히 120개 근처면 경계가 흔들릴 수 있다(해석).
- **이 히스토그램의 쓰임**: 제약 제안 규칙 중 `CategoricalRangeRule`이 프로파일의 히스토그램을 사용해 IS IN 제약을 제안한다. 히스토그램이 없으면 그 규칙은 적용되지 않는다(소스 조건 `profile.histogram.isDefined`). → [관측 값 목록의 닫힌 집합 가정](#closed-set-value-assumption)
- **성능**(해석): 값이 많은 컬럼의 히스토그램은 비용이 커서 임계값으로 제한한다. 임계값을 올리면 더 많은 컬럼에 제안이 붙지만 계산 시간이 늘어난다.
- **튜닝 예**(시그니처 기반, 실행 안 함): `ConstraintSuggestionRunner().onData(df).addConstraintRules(Rules.DEFAULT).withLowCardinalityHistogramThreshold(200).run()`.
- **한계**: 임계값 아래라도 값이 수십 개면 빈도표를 읽기 어렵다. 분포는 상위 몇 개만 보고 나머지는 "기타"로 묶어 해석한다(해석).

## 그림으로 보기
```mermaid
flowchart LR
    A["1차: 고유값 수 근사"] --> Q{"< 120?"}
    Q -->|예| H["3차: 값별 빈도표 계산"]
    Q -->|아니오| N["히스토그램 없음"]
```

```mermaid
flowchart TB
    H2["히스토그램"] --> R["CategoricalRangeRule 입력"] --> S["IS IN 제안"]
```

## 예시
- 상태 코드(5종), 국가(수십 개) → 히스토그램 있음. 사용자 ID(수백만) → 없음.
- 임계값을 50으로 낮춰 계산 시간을 줄이는 대신 제안 범위가 좁아짐.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 저카디널리티 | 고유값이 적음(범주형) |
| 고카디널리티 | 고유값이 많음(ID 등) |
| 히스토그램(값별 빈도) | 범주별 개수 |
| 수치 히스토그램(구간) | 숫자 구간별 개수(다른 개념) |

## 더 읽을거리
- [ColumnProfiler.scala](https://github.com/awslabs/deequ/blob/master/src/main/scala/com/amazon/deequ/profiles/ColumnProfiler.scala) — 기본 임계값 120과 3차 훑기
- [ConstraintSuggestionRunBuilder.scala](https://github.com/awslabs/deequ/blob/master/src/main/scala/com/amazon/deequ/suggestions/ConstraintSuggestionRunBuilder.scala) — `withLowCardinalityHistogramThreshold`
