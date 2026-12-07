# Deequ 기본 구간 전략 확인

> Deequ의 제약 제안 규칙이 쓰는 신뢰구간 전략의 기본값을 소스에서 직접 확인하라는 점검 항목. 권장 방식(Wilson)과 기본값(Wald)이 다를 수 있다.

## 쉽게 말하면
자동차 설명서가 "A 타이어 권장"이라고 써 있는데 출고 때 기본 장착은 B 타이어인 상황이다. 기본값을 그대로 쓰는 사람은 권장사항을 모른 채 B를 쓴다. 설정을 안 건드렸다면 어느 쪽이 적용되는지 직접 확인해야 한다.

## 자세히
(Deequ GitHub 소스(`awslabs/deequ`, master)를 2026-12-07에 직접 읽음. Deequ를 실행하지는 않았다.)
- **기본값(소스)**: `ConfidenceIntervalStrategy.scala`에 `defaultConfidence = 0.95`, `defaultIntervalStrategy = WaldIntervalStrategy()`로 적혀 있다.
- **권장과 충돌**: `WaldIntervalStrategy.scala`는 `@deprecated("WilsonScoreIntervalStrategy is recommended for calculating confidence interval")`로 표시되고, 주석에 "표본이 작거나 비율이 0 또는 1에 가까울 때 문제이며 포괄률이 더 낮다"고 적혀 있다. 즉 기본값이 폐기 예정 표시된 클래스다.
- **규칙에서의 사용**: `RetainCompletenessRule`은 생성자 인자 `intervalStrategy`의 기본값으로 위 `defaultIntervalStrategy`를 쓴다. 따로 지정하지 않으면 Wald가 적용된다.
- **영향 크기**(이 루틴의 직접 시뮬레이션, 참 완전성 0.95): 표본 100건에서 제안된 규칙이 새 1,000건 배치에서 **거짓 실패**하는 비율이 Wald 6.9%, Wilson 0.1%였다. 표본이 1,000건이면 3.8% 대 2.6%로 차이가 줄었다. 자세한 설정은 [소표본 제안의 위험](#small-sample-suggestion-risk).
- **점검 방법**(제안): ① 사용 중인 Deequ 버전의 소스/릴리스에서 기본 전략을 확인, ② 제안 규칙 생성 코드에 `RetainCompletenessRule(intervalStrategy = WilsonScoreIntervalStrategy())`처럼 명시, ③ 버전을 올릴 때 기본값이 바뀌었는지 변경 이력을 본다. 이 코드 형태는 소스의 생성자 시그니처에서 도출한 것이며 실행해 보지는 않았다.
- 기본값은 버전에 따라 달라질 수 있으므로 이 글의 확인 시점(2026-12-07, master)을 함께 기억한다.

## 그림으로 보기
```mermaid
flowchart LR
    R["RetainCompletenessRule"] --> I["intervalStrategy 인자"] --> D["기본값: Wald<br/>폐기 예정 표시"]
    I --> W["명시 시: Wilson 권장"]
```

```mermaid
flowchart TB
    C["점검"] --> V["버전별 소스 확인"]
    C --> E["코드에 전략 명시"]
    C --> T["제안 임계값 시뮬레이션"]
```

## 예시
- 신규 프로젝트: Deequ 제안 코드에서 전략을 명시해 팀 합의를 코드로 남긴다.
- 기존 프로젝트: 이미 제안된 임계값이 Wald 기반인지 확인하고 Wilson 기반과 비교.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 기본값 | 설정 안 하면 적용되는 값 |
| 권장값 | 문서·주석이 추천하는 값 |
| [Wald](#wald-interval-limits) | 단순, 소표본 부정확 |
| [Wilson](#wilson-completeness-bound) | 안정적 |

## 더 읽을거리
- [ConfidenceIntervalStrategy.scala](https://github.com/awslabs/deequ/blob/master/src/main/scala/com/amazon/deequ/suggestions/rules/interval/ConfidenceIntervalStrategy.scala) — 기본 전략 정의
- [WaldIntervalStrategy.scala](https://github.com/awslabs/deequ/blob/master/src/main/scala/com/amazon/deequ/suggestions/rules/interval/WaldIntervalStrategy.scala) — 폐기 주석
