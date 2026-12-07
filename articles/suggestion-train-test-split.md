# 제안의 train/test 분할 평가

> Deequ 제약 제안을 데이터 일부(예: 90%)로 만들고 나머지(10%)에서 그 제안이 통과하는지 확인하는 기능. 제안이 과적합됐는지 점검한다.

## 쉽게 말하면
학생이 기출문제 90%로 공부해 "이런 유형이 나온다"는 규칙을 만들고, 남겨 둔 10% 문제로 정말 맞는지 시험해 보는 것이다. 공부한 문제로만 채점하면 당연히 맞기 때문에 따로 떼어 둔 데이터가 필요하다.

## 자세히
(Deequ 소스 `ConstraintSuggestionRunBuilder.scala`, `ConstraintSuggestionRunner.scala`, master, 2026-12-07에 읽음. 실행하지는 않았다.)
- **API(소스)**: `useTrainTestSplitWithTestsetRatio(testsetRatio: Double, testsetSplitRandomSeed: Option[Long] = None)`. 주석: "데이터 일부에서 제약 제안을 실행하고 hold-out 테스트 세트에서 제안을 평가한다. 비율은 0과 1 사이."
- **검증(소스)**: 비율은 `0 < ratio < 1`이어야 하며 아니면 "Testset ratio must be in ]0, 1[" 오류.
- **분할(소스)**: 학습 비율 = 1 − 테스트 비율. 난수 시드가 있으면 `randomSplit(Array(학습, 테스트), 시드)`, 없으면 시드 없이 분할한다. 시드를 주면 재현 가능하다.
- **동작**(소스 구조에서 도출): 학습 데이터로 프로파일링해 제약을 제안하고, 테스트 데이터에 제안된 제약을 적용해 통과 여부를 결과에 함께 보여 준다. 구체적인 결과 필드는 이 글에서 확인하지 않았다.
- **의미**(해석): 제안은 학습 표본의 모양을 그대로 굳힌 것이라 같은 표본에서는 항상 통과한다. hold-out 평가는 "새 데이터에서도 통과하는가"에 가까운 정보를 준다. 아래 [관측 값 목록의 닫힌 집합 가정](#closed-set-value-assumption)에서 보듯 소표본에선 실패가 흔하다.
- **한계**(해석): 테스트 10%도 같은 시기의 데이터라 시간이 지나며 바뀌는 분포 변화(드리프트)는 잡지 못한다. 시점이 다른 데이터로 별도 검증이 필요하다.
- 호출 예(시그니처에서 조합한 형태, 실행 안 함): `ConstraintSuggestionRunner().onData(df).addConstraintRules(Rules.DEFAULT).useTrainTestSplitWithTestsetRatio(0.1, Some(0L)).run()`.

## 그림으로 보기
```mermaid
flowchart LR
    D["데이터"] --> S["분할"] --> T["학습 90%: 제안 생성"] --> E["테스트 10%: 제안 평가"]
    S --> E
```

```mermaid
flowchart TB
    A["같은 표본으로 평가"] --> X["항상 통과: 과신"]
    B["hold-out으로 평가"] --> Y["새 데이터 통과 여부 확인"]
```

## 예시
- 시드를 고정해 두 번 실행했을 때 같은 분할이 나오는지 확인(재현성).
- 테스트에서 실패한 제안은 사람이 검토해 완화하거나 폐기.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 제안 평가 분할 | 제안 규칙의 hold-out 검증 |
| 모델 train/test | 모델 성능 평가, 목적 다름 |
| 시간 분할 | 시점이 다른 데이터로 검증 |
| 교차검증 | 여러 번 분할(이 기능은 1회) |

## 더 읽을거리
- [ConstraintSuggestionRunBuilder.scala](https://github.com/awslabs/deequ/blob/master/src/main/scala/com/amazon/deequ/suggestions/ConstraintSuggestionRunBuilder.scala) — API 시그니처와 주석
- [ConstraintSuggestionRunner.scala](https://github.com/awslabs/deequ/blob/master/src/main/scala/com/amazon/deequ/suggestions/ConstraintSuggestionRunner.scala) — 분할 구현
