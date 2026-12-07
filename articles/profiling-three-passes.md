# 프로파일링의 세 번 훑기

> Deequ의 `ColumnProfiler`가 대용량 데이터(TB급)를 셔플 없이 세 번만 읽어 컬럼별 프로파일을 만드는 방식.

## 쉽게 말하면
도서관 책 100만 권의 통계를 낼 때 책마다 따로 세지 않고 서가를 딱 세 번만 돈다. 첫 바퀴에 "몇 권, 몇 종류"를 세고, 둘째 바퀴에 "숫자 책의 평균"을 내고, 셋째 바퀴에 "종류가 적은 열만 값별 개수"를 센다.

## 자세히
(Deequ 소스 `ColumnProfiler.scala`, master, 2026-12-07에 읽음. 실행하지 않음.)
- **소스 주석**: "단일 컬럼 프로파일을 데이터에 대한 **세 번의 스캔**으로 계산하며 대용량(TB) 데이터셋을 겨냥한다."
- **1차**: 레코드 수, 각 컬럼의 데이터 타입, 근사 고유값 수, 완전성. 문자열 컬럼은 타입 감지와 최소·최대 길이도 한다. 콘솔에 `PROFILING: Computing generic column statistics in pass (1/3)...`가 출력된다(상태 메시지 옵션 사용 시). → [문자열 입력의 타입 추론](#string-typed-type-inference)
- **2차**: 숫자 컬럼의 최소, 최대, 평균 등. 소스 주석은 "min, max, mean"이라 하나 실제 코드는 `Minimum`, `Maximum`, `Range`, `InterquartileRange`, `Mean`, `StandardDeviation`, `Variance`, `Skewness`, `Kurtosis`, `Sum`, `ZerosCount`를 필수로 계산한다. KLL 스케치(분위수 근사)는 `kllProfiling` 옵션일 때만 추가된다. 주석에는 "분위수는 스캔 공유가 가능해지면 추가"라는 미래 계획이 적혀 있다. → [NumericColumnProfile](#numeric-column-profile)
- **3차**: 고유값이 임계값(기본 120) 미만인 컬럼의 히스토그램. → [저카디널리티 히스토그램](#low-cardinality-histogram)
- **왜 세 번인가**(해석): 각 단계가 앞 단계 결과(타입·고유값 수)에 의존한다. 타입이 있어야 숫자 컬럼을 고르고, 고유값 수가 있어야 히스토그램 대상을 고른다. 그래도 컬럼 수와 무관하게 스캔 횟수는 고정이라 확장성이 좋다.
- **캐시 옵션**: 빌더에 `cacheInputs` 옵션이 있어 입력을 캐시할 수 있다(소스에서 `cacheInputs`의 존재를 확인, 효과는 확인하지 않음).
- **재사용**: 메트릭 저장소를 쓰면 이전 지표를 재사용하고 계산을 줄일 수 있다(소스에 `ReusingNotPossibleResultsMissingException`이 있어 설계상 가능함을 확인).

## 그림으로 보기
```mermaid
flowchart LR
    P1["1차: 수·타입·고유값·완전성"] --> P2["2차: 숫자 통계"] --> P3["3차: 저카디널리티 히스토그램"] --> R["컬럼 프로파일"]
```

```mermaid
flowchart TB
    S["스캔 횟수"] --> F["컬럼 수와 무관하게 3회 고정"]
```

## 예시
- 수백 컬럼 테이블도 3번 읽기로 프로파일 → 제약 제안의 입력.
- 상태 메시지를 켜서 어느 단계에서 오래 걸리는지 확인.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 세 번 훑기 | 단계별 의존 계산, 스캔 수 고정 |
| 컬럼별 개별 쿼리 | 컬럼 수만큼 스캔 |
| 샘플링 프로파일 | 일부 행만 사용, 정확도 희생 |
| [컬럼 프로파일](#column-profile) | 이 과정의 결과물 |

## 더 읽을거리
- [ColumnProfiler.scala](https://github.com/awslabs/deequ/blob/master/src/main/scala/com/amazon/deequ/profiles/ColumnProfiler.scala) — 세 단계 주석과 구현
