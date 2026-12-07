# Deequ 이상 탐지 검사

> 저장해 둔 이전 지표와 이번 지표를 비교해, 지표가 평소와 달리 급변하면 경고를 내는 Deequ의 `addAnomalyCheck`.

## 쉽게 말하면
체중계 기록을 매일 남겨 두고 "어제보다 10kg 이상 늘면 경고"를 켜 놓는 것이다. 기준 숫자를 사람이 고정하지 않고, 지난 기록과 비교해서 이상을 잡는다.

## 자세히
(Deequ 소스 `VerificationRunBuilder.scala`, `AnomalyDetector.scala`, `AbsoluteChangeStrategy.scala` 등, master, 2026-12-07에 읽음. Deequ를 실행하지는 않았다.)
- **호출**: `VerificationSuite().useRepository(repo).saveOrAppendResult(newKey).addAnomalyCheck(전략, 분석기, 설정)`. 소스 시그니처에 `addAnomalyCheck[S <: State[S]](..., anomalyCheckConfig: Option[AnomalyCheckConfig] = None)`가 있고, 설정이 없으면 기본은 `AnomalyCheckConfig(CheckLevel.Warning, 설명)`이다. 즉 기본 수준은 **경고(Warning)**.
- **탐지기**: `AnomalyDetector(strategy).isNewPointAnomalous(historicalDataPoints, newPoint)`. 과거 이력이 **비어 있으면 안 되고**(`require(historicalDataPoints.nonEmpty)`), **새 점의 시각이 이력의 마지막 시각보다 뒤여야** 한다(아니면 오류). 이력은 시각순으로 정렬한 뒤 새 점을 붙여 전략을 돌린다.
- **전략 예: AbsoluteChangeStrategy**: 값의 **절대 변화량**으로 이상을 판정한다. 인자 `maxRateDecrease`, `maxRateIncrease`, `order`(차분 차수). 소스 주석 예: `AbsoluteChangeStrategy(Some(-10.0), Some(10.0), 1)`은 1차 차분을 구해 한 시점에 10.0보다 크게 변하면 이상으로 표시한다. order=0이면 `SimpleThresholdStrategy`처럼 동작한다.
- **이름 주의**: `RateOfChangeStrategy`는 폐기(deprecated)되었고 실제로는 절대 변화를 감지하므로 `AbsoluteChangeStrategy`로 옮겨졌다. **상대 변화율**을 원하면 `RelativeRateOfChangeStrategy`를 쓴다(소스 주석).
- **직접 구현한 장난감 확인**(이 루틴, 파이썬으로 위 규칙을 흉내 냄, Deequ 실행 아님): 값 [100,102,99,101,130,128]에 임계 (−10, +10), 1차 차분을 적용하면 인덱스 4(101→130, +29)만 이상으로 표시된다.
- **운영 팁**(해석): 이상 탐지는 이력이 쌓여야 의미가 있다. 이력 저장소를 먼저 정하고([FileSystem](#filesystem-metrics-repository)), 태그로 환경을 구분한다([ResultKey 태그](#result-key-tags)).

## 그림으로 보기
```mermaid
flowchart LR
    H["이력 지표(저장소)"] --> D["이상 탐지 전략"]
    N["오늘 지표"] --> D
    D --> R{"변화 한도 초과?"}
    R -->|예| W["경고"]
    R -->|아니오| O["정상"]
```

```mermaid
flowchart TB
    A["절대 변화 AbsoluteChange"] --> X["±10 같은 고정 폭"]
    B["상대 변화 RelativeRateOfChange"] --> Y["이전 값 대비 비율"]
```

## 예시
- 일일 행 수가 어제 대비 ±10,000 이상 변하면 경고(절대) / ±20% 이상 변하면 경고(상대).
- 고정 임계값이 정하기 어려운 지표(매출 건수 등)에 이력 기반 탐지를 쓴다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 이상 탐지 검사 | 이력과 비교 |
| 고정 임계값 제약 | 사람이 정한 상수와 비교 |
| 절대 변화 | 값 차이의 크기 |
| 상대 변화율 | 이전 값 대비 비율 |

## 더 읽을거리
- [AbsoluteChangeStrategy.scala](https://github.com/awslabs/deequ/blob/master/src/main/scala/com/amazon/deequ/anomalydetection/AbsoluteChangeStrategy.scala) — 전략 설명과 예
- [AnomalyDetector.scala](https://github.com/awslabs/deequ/blob/master/src/main/scala/com/amazon/deequ/anomalydetection/AnomalyDetector.scala) — 이력 요건·시각 검증
