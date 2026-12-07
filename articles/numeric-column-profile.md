# NumericColumnProfile

> Deequ가 숫자 컬럼에 대해 만드는 프로파일. 완전성·타입 정보에 더해 최솟값·최댓값·평균·표준편차 같은 통계를 담는다.

## 쉽게 말하면
학생 성적표의 숫자 열에 대해 "최저점, 최고점, 평균, 흩어진 정도"를 한 장에 요약한 카드다. 숫자가 아닌 열은 이런 통계가 없고 더 단순한 카드를 받는다.

## 자세히
(Deequ 소스 `ColumnProfile.scala`, `ColumnProfiler.scala`, master, 2026-12-07에 읽음. 실행하지 않음.)
- **필드(소스)**: `column`, `completeness`, `approximateNumDistinctValues`, `dataType`, `isDataTypeInferred`, `typeCounts`, `histogram`, `kll`(옵션), `zerosCount`, `mean`, `maximum`, `minimum`, `range`, `interquartileRange`, `sum`, `stdDev`, `variance`, `skewness`, `kurtosis`, `approxPercentiles`. 통계 필드는 대부분 `Option`이다(계산 실패·미계산 가능).
- **어떤 분석기로 만드나(소스)**: 필수 분석기 `Minimum, Maximum, Range, InterquartileRange, Mean, StandardDeviation, Variance, Skewness, Kurtosis, Sum, ZerosCount`. KLL 스케치(`kll`, 분위수 근사)는 프로파일러의 `kllProfiling` 옵션이 켜졌을 때만 추가된다.
- **다른 프로파일**: `StandardColumnProfile`(일반: 완전성·근사 고유값·타입·타입별 개수·히스토그램), 그리고 문자열용 프로파일(문자열 컬럼의 `MinLength`·`MaxLength` 활용). 숫자 컬럼만 위 통계를 가진다.
- **제약 제안에서의 쓰임**: `NonNegativeNumbersRule`은 `NumericColumnProfile`의 `minimum`이 0 이상이면 "음수 없음" 제약을 제안한다(소스). → [결함의 정상화 위험](#defect-normalization-risk)
- **읽는 요령**(해석): 평균과 중앙값(근사 분위수) 차이가 크면 치우친 분포, `zerosCount`가 많으면 0 기본값 채움 의심, `range`·`stdDev`가 비정상으로 크면 이상치를 확인한다. `skewness`, `kurtosis`는 분포 모양 지표다.
- **주의**: 문자열로 저장된 숫자도 타입 추론으로 숫자 프로파일을 받을 수 있다. → [문자열 입력의 타입 추론](#string-typed-type-inference)

## 그림으로 보기
```mermaid
flowchart LR
    C["숫자 컬럼"] --> A["필수 분석기 11종"] --> P["NumericColumnProfile"]
    K["kllProfiling 옵션"] --> P
```

```mermaid
flowchart TB
    P2["프로파일 종류"] --> S["Standard: 일반 정보"]
    P2 --> Nm["Numeric: + 통계 11종"]
    P2 --> St["String: 문자열 길이 등"]
```

## 예시
- `profile.minimum`이 0 이상이면 "음수 없음" 제안의 근거가 된다.
- `zerosCount / numRecords`로 0 비율을 계산해 "0이 비정상적으로 많은 컬럼" 점검.

## 헷갈리는 것과 비교
| 프로파일 | 담는 정보 |
|---|---|
| Standard | 완전성·고유값·타입·히스토그램 |
| Numeric | Standard + 숫자 통계 |
| String | 문자열 컬럼 정보(길이 등) |
| [프로파일링 3번 훑기](#profiling-three-passes) | 이 프로파일을 만드는 과정 |

## 더 읽을거리
- [ColumnProfile.scala](https://github.com/awslabs/deequ/blob/master/src/main/scala/com/amazon/deequ/profiles/ColumnProfile.scala) — 프로파일 케이스 클래스
- [ColumnProfiler.scala](https://github.com/awslabs/deequ/blob/master/src/main/scala/com/amazon/deequ/profiles/ColumnProfiler.scala) — 숫자 분석기 목록
