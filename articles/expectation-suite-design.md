# Expectation 스위트 설계

> **스위트(suite)**는 한 데이터셋에 거는 검증 규칙(Expectation)들의 묶음이다. 규칙을 **컬럼 단위로 묶고, "필수(비어 있지 않음·유일)" 규칙과 "값(형식·범위)" 규칙을 짝지어** 설계하면 실패 원인을 읽기 쉽다.

## 쉽게 말하면
입국 심사대에는 순서가 있다. 먼저 "여권을 가져왔나"(필수), 그다음 "여권이 유효한가"(값). 여권이 없는데 유효성부터 따지면 의미가 없다. 규칙도 "있는가 → 맞는가" 순서로 짜야 결과가 이해된다.

## 자세히
(GX 0.18.22 pandas 백엔드에서 글쓴이가 직접 실행해 확인했다. 설계 원칙은 글쓴이의 제안이다.)
- **직접 만든 스위트**: 4행 데이터 `id=[1,2,3,3]`, `email=["a@x.com",None,"bad","c@y.kr"]`, `age=[20,35,-1,200]`에 5개 규칙을 컬럼별로 걸었다: `id` 결측 불허·유일, `email` 결측 불허(`mostly=0.95`)·이메일 형식, `age` 0~120 범위. 결과 `statistics`는 평가 5개·성공 1개·실패 4개·성공률 20.0%였다.
- **규칙별 결과(직접 확인)**: `id not_be_null` 성공(위반 0), `id be_unique` 실패(위반 2: 중복 3 두 건), `email not_be_null` 실패(위반 1, `mostly=0.95`), `email match_regex` 실패(위반 1: `bad`), `age be_between` 실패(위반 2: -1·200). **컬럼명과 규칙 이름만 나열해도** 어느 열의 어떤 성격(필수/유일/형식/범위)이 깨졌는지 한눈에 보였다.
- **짝짓기 원칙(제안)**: ① **필수 규칙을 값 규칙 앞에** 둔다. 결측이 먼저 잡히면 형식 위반 수와 구분된다. ② 형식·범위 규칙은 결측을 제외하고 평가될 수 있으므로([missing과 unexpected의 차이](#missing-vs-unexpected-fields)) **결측은 필수 규칙이 따로 책임진다**. ③ `mostly`는 규칙마다 근거를 달아 쓴다([mostly 파라미터](#mostly-parameter)); 필수 열은 1.0. ④ 한 열당 규칙을 3~5개 안팎으로 두어 해석 가능하게 유지. ⑤ 키 열은 `not_be_null` + `be_unique`를 한 쌍으로.
- **함정(직접 확인)**: `validator.get_expectation_suite()`를 호출하자 **성공한 규칙 1개(`not_be_null:id`)만** 반환됐다. 기본 설정이 **실패한 기대를 버리기** 때문이다. 실패한 규칙까지 스위트에 저장하려면 저장 때 `discard_failed_expectations=False`를 명시해야 한다(앞서 체크포인트 실험에서 쓴 방식). 처음 규칙을 시험 삼아 만든 뒤 저장할 때 규칙이 사라진 줄 모르고 지나가기 쉽다.
- **운영 팁(해석)**: 스위트는 **데이터셋 단위**로 파일 하나, 규칙은 **컬럼 순서**대로. 규칙 변경은 PR로 리뷰하고 [스위트 버전](#suite-version-in-metrics)을 지표와 함께 기록한다. 소유자와 근거를 `meta`에 적는다.
- **한계**: 규칙 수가 많다고 품질이 보장되지는 않는다. 비즈니스 중요도가 높은 열부터 규칙을 넣고, 경보 피로를 줄인다([경보 임계값](#data-quality-alert-thresholds)).

## 그림으로 보기
```mermaid
flowchart TD
  S["스위트(데이터셋 단위)"] --> C1["id: 필수 → 유일"]
  S --> C2["email: 필수(mostly) → 형식"]
  S --> C3["age: 범위"]
  C1 --> R["컬럼·성격별로 읽히는 결과"]
  C2 --> R
  C3 --> R
```
```mermaid
flowchart LR
  A["1. 필수<br/>not_be_null"] --> B["2. 유일·형식·범위"]
  B --> C["3. 분포·관계 규칙"]
```

## 예시
```python
v.expect_column_values_to_not_be_null("id")
v.expect_column_values_to_be_unique("id")
v.expect_column_values_to_not_be_null("email", mostly=0.95)
v.expect_column_values_to_match_regex("email", r"^[^@\s]+@[^@\s]+\.[a-z]+$")
v.expect_column_values_to_be_between("age", min_value=0, max_value=120)
v.save_expectation_suite(discard_failed_expectations=False)   # 실패한 규칙도 저장
```
- 업무 장면: 고객 테이블 스위트를 열 순서대로 정리해, 검증 실패 시 "email: 형식" 한 줄만 봐도 담당자가 원인을 바로 안다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 스위트 | 한 데이터셋의 규칙 묶음 |
| 체크포인트 | 스위트와 데이터를 묶어 실행 |
| [필수 열 규칙](#required-column-rules) | 스위트의 필수 규칙 파트 |
| 개별 Expectation | 규칙 하나 |

## 더 읽을거리
- [Standard arguments for Expectations (GX 0.18)](https://docs.greatexpectations.io/docs/0.18/reference/learn/expectations/standard_arguments/) — `mostly` 등 공통 인수(앞 노드에서 직접 읽음).
- 이 노드의 동작은 GX 0.18.22를 직접 실행해 확인한 것이다.
