# between 경계 포함 여부

> DQDL의 `between x and y`가 양 끝값 x·y를 범위에 **포함하는지**는 문서 서술("exclusive")만으로는 헷갈리기 쉬워, 경계값이 데이터에 실제로 나올 수 있는 규칙은 작은 테스트 데이터로 직접 확인해야 한다.

## 쉽게 말하면
"9시와 18시 사이에 오세요"라고 할 때 9시 정각에 온 사람은 되는가? 사람마다 해석이 다르다. 데이터 규칙에서도 `between 80 and 100`일 때 평균이 정확히 100이면 통과인지 실패인지가 갈린다. 평소엔 값이 경계에 걸릴 일이 드물어 문제가 안 보이다가, 어느 날 정확히 경계값이 나오면 알림이 울린다.

## 자세히
(AWS Glue 「DQDL reference」의 Expressions 표를 직접 열어 확인했다. Glue를 실제로 실행해 경계 동작을 시험하지는 못했다.)
- **문서의 서술**: `between x and y`는 "범위(**exclusive**)에 들어오면 true", `not between x and y`는 "범위(**inclusive**)에 들어오지 않으면 true"라고 적혀 있다. 둘 다 숫자·날짜 타입에만 쓰라고 한다.
- **읽는 법 둘**: 두 문장은 서로 여집합이라 모순은 아니다. `between`이 끝값을 제외하면 `not between`은 끝값을 포함해야 맞는다. 다만 "exclusive"가 "양 끝 제외"를 뜻하는지 독자마다 달리 읽을 수 있고, 문서가 `>=`·`<=`처럼 명시한 표기가 아니라서 불확실성이 남는다(주장: 문서대로면 `between 8 and 100`은 8<값<100이어야 하지만 실제 동작은 확인하지 못함).
- **문서 속 단서**: 동적 규칙 예시에 `DistinctValuesCount "colA" between min(last(10))-1 and max(last(10))+1`이 있다. 최근 값의 최소·최대에 ±1을 줘서 끝값을 확실히 포함시키려는 모양새로, 끝값 제외 해석과 맞는다(해석이며 문서가 이유를 밝히지는 않음).
- **안전한 설계(제안)**: ① 포함이 필요하면 `>= x` 와 `<= y`를 복합 규칙으로 쓴다(`(Mean "c" >= 80) and (Mean "c" <= 100)`) ② 끝값이 실제로 나오는 컬럼(예: 0, 100점)은 경계 시험 행을 넣은 샘플로 먼저 돌려 본다 ③ 시험 결과를 팀 문서에 남긴다.
- **날짜도 같다**: `between "2022-05-31" and "2022-06-30"`에서 5/31과 6/30 당일 데이터가 걸리는지 같은 방식으로 시험한다.

## 그림으로 보기
```mermaid
flowchart LR
    A["x"] --- B["범위 안"] --- C["y"]
    A -. "끝값 포함?" .-> Q{"시험으로 확인"}
    C -. "끝값 포함?" .-> Q
```

```mermaid
flowchart TD
    S["경계값이 실제로 나오는가?"] -->|아니오| O["between 그대로 사용"]
    S -->|예| T["시험 행으로 동작 확인"]
    T --> R["명시적 >= <= 복합 규칙으로 교체"]
```

## 예시
- 점수 컬럼이 0~100 정수이고 만점이 흔하다 → `ColumnValues "score" between 0 and 100`은 0과 100이 실패할 수 있으니 `>= 0`, `<= 100`으로 쓴다.
- 시험 방법: 값 0, 1, 99, 100만 든 4행 테이블에 규칙을 돌려 어떤 행이 실패로 나오는지 본다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| `between x and y` | 문서상 끝값 제외(exclusive). 시험 권장 |
| `>= x` + `<= y` | 끝값 포함이 명확 |
| `not between` | between의 여집합. 끝값이 걸림 |
| [with threshold](#dqdl-threshold-expression) | 값 하나가 아니라 만족 비율의 범위에 between을 쓸 수도 있음 |
| [허용 비율 설계](#tolerance-ratio-design) | threshold 값 자체를 정하는 문제 |

## 더 읽을거리
- [DQDL reference (AWS Glue 문서)](https://docs.aws.amazon.com/glue/latest/dg/dqdl.html) — Supported DQDL expressions 표와 동적 규칙 예시(직접 확인)
