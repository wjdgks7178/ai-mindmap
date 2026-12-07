# RetainCompletenessRule

> Deequ가 컬럼의 관측 완전성(채워진 비율)이 0.2 초과 1.0 미만일 때, 신뢰구간 하한을 기준으로 "이 정도 이상은 채워져야 한다"는 제약을 제안하는 규칙.

## 쉽게 말하면
설문 20명 중 18명이 응답한 항목을 보고 "응답률 90%"라고 못 박지 않고, "95% 확신으로 최소 이 정도"라는 보수적 하한을 기준선으로 삼는 규칙이다. 완전히 채워진 컬럼(100%)이나 거의 빈 컬럼(20% 이하)에는 적용하지 않는다.

## 자세히
(Deequ 소스 `RetainCompletenessRule.scala`, master, 2026-12-07 직접 읽음. 실행은 하지 않음.)
- **적용 조건**: `profile.completeness > 0.2 && profile.completeness < 1.0`(기본 `minCompleteness=0.2`, `maxCompleteness=1.0`). 따라서 100% 채워진 컬럼은 이 규칙이 아니라 다른 규칙(완전 채움)이 담당한다.
- **계산**: 컬럼 완전성을 이항 변수로 모델링해 신뢰구간을 구하고 그 **lowerBound**를 목표 완전성으로 삼는다. `completenessConstraint(컬럼, _ >= 목표)`를 만든다.
- **설명 문구**: `'컬럼' has less than N% missing values`, N = `((1 − 목표) × 100).toInt`(정수 절단).
- **코드 제안 문자열**: `.hasCompleteness("컬럼", _ >= 목표, Some("It should be above 목표!"))`.
- **구간 전략**: 생성자 인자 `intervalStrategy`(기본값 `defaultIntervalStrategy`, 현재 Wald). → [Deequ 기본 구간 전략 확인](#deequ-default-interval-strategy)
- **직접 계산 예**(Wilson 하한을 소수 둘째 자리로 내림, 신뢰수준 0.95): 표본 100건, 완전성 0.98이면 하한 0.92(검증: [Wilson 완전성 하한](#wilson-completeness-bound) 글의 표). 즉 "누락 8% 미만"이 제안된다.
- **한계**: 표본이 작으면 구간이 넓어 기준이 느슨해지고, 표본이 크면 촘촘해진다. 하한은 "표본 안에서 관측된 상태"를 일반화한 가정이므로 데이터 분포가 바뀌면 틀린다.

## 그림으로 보기
```mermaid
flowchart LR
    P["프로파일: 완전성 p̂"] --> C{"0.2 < p̂ < 1.0?"}
    C -->|예| I["신뢰구간 하한 계산"] --> K["제약: 완전성 ≥ 하한"]
    C -->|아니오| N["이 규칙은 제안 없음"]
```

```mermaid
flowchart TB
    S["표본 n"] --> B["구간 폭"]
    B --> L["하한 = 보수적 기준선"]
```

## 예시
- 컬럼 `email`의 관측 완전성 0.97, 레코드 1,000개 → 하한 기반 제약 `hasCompleteness("email", _ >= 0.95)` 같은 제안(수치는 구간 전략에 따라 달라짐).
- 수강생 실습: n을 20·100·1,000으로 바꿔 하한이 어떻게 변하는지 계산.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| RetainCompletenessRule | 일부 비어 있는 컬럼에 하한 제약 |
| CompleteIfCompleteRule(다른 규칙) | 100% 채워진 컬럼에 전부 채움 제약(이름과 동작은 소스로 직접 확인하지 않음) |
| 신뢰구간 하한 | 보수적 기준선 |
| 임계값 고정 | 사람이 정한 상수 |

## 더 읽을거리
- [RetainCompletenessRule.scala](https://github.com/awslabs/deequ/blob/master/src/main/scala/com/amazon/deequ/suggestions/rules/RetainCompletenessRule.scala) — 규칙 소스
