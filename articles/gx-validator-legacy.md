# GX Validator 옛 스타일

> `validator.expect_column_...()`처럼 **검증기(Validator) 객체에 규칙을 바로 호출해 시험해 보는 옛 방식**(0.18까지)이다. GX Core 1.0(2024-08-28 공지)에서 "Validator와 그 워크플로는 사라졌다"고 안내됐다. 이 사이트의 GX 실험 노드들이 이 옛 방식을 쓴 이유와 한계를 정리한다.

## 쉽게 말하면
연습장에 문제를 풀어 보며 정답을 바로 확인하던 방식이 새 교재에서는 없어지고 "채점표를 먼저 만들어 제출"하는 방식으로 바뀐 것이다. 옛 방식은 빠르게 실험하기 좋지만 새 교재에서는 통하지 않는다.

## 자세히
(GX 블로그 「Changes to know for GX Core 1.0」(2024-08-28)을 직접 읽었고, 옛 방식 동작은 글쓴이가 GX 0.18.22로 직접 실행해 확인했다. 새 방식의 정확한 코드는 이번에 읽은 자료로는 확인하지 못했다.)
- **옛 스타일의 모습(직접 실행)**: `v = gx.from_pandas(df)`로 데이터프레임을 감싼 뒤 `v.expect_column_values_to_not_be_null("a")`처럼 호출하면 **즉시 결과**가 나온다. 이어서 `v.validate()`로 전체 결과를 모은다. 이 사이트의 앞 노드에서 `mostly`, `result_format`, `$PARAMETER` 같은 동작을 빠르게 확인한 방식이 모두 이것이다. 체크포인트는 `context.add_or_update_checkpoint(... validations=[{batch_request, expectation_suite_name}])`로 만들었다([CI에서 GX 실행](#gx-ci-run)).
- **1.0의 변화(공식 블로그 직접 읽음)**: "**Validator와 그 워크플로는 더 이상 없다.**" `batch_request`와 `batching_regex`는 사라지고 **BatchDefinition**을 쓴다. 체크포인트에서는 "템플릿·참조 설정이 없어졌고" **Validations 목록이 Expectation Bindings로 대체**됐다(BatchDefinition과 ValidationDefinition을 연결). 2023년에 폐기된 **블록 스타일 데이터 소스도 제거**됐고, 커스텀 기대는 핵심 기대를 상속하는 방식으로 바뀌었으며(SQL/Spark-SQL용 `UnexpectedRowsExpectation` 추가), "설정 파일 편집은 없고" 자격증명 외 설정은 파이썬에 둔다고 한다. `context.checkpoints` 같은 컬렉션이나 프로파일러는 이 글에 언급이 없었다.
- **옛 스타일의 쓰임(해석)**: 0.18 계열 프로젝트의 유지보수, 규칙의 동작을 빠르게 시험하는 탐색, 교육용 설명. 새 프로젝트는 1.x 방식을 기준으로 하는 편이 안전하다.
- **마이그레이션 주의(해석)**: ① 옛 `validator.expect_*` 호출을 새 방식의 **기대 객체**(예: `gx.expectations.ExpectColumnMaxToBeBetween(...)`)와 검증 정의로 옮겨야 하는지 ② `batch_request` → BatchDefinition ③ 체크포인트의 `validations` → 새 구조. 정확한 대응은 공식 마이그레이션 자료로 확인한다(검색에서 한 자료는 1.0 시험판 문서에서 마이그레이션 가이드가 빠졌다고 적었으나 직접 확인하지 못했다).
- **이 사이트 노드의 해석 방법**: 다른 노드의 "GX 0.18.22로 직접 실행" 표기는 **옛 스타일**이다. 개념(`mostly`, 결과 필드, `$PARAMETER`)은 이어지지만 **메서드 이름과 호출 방식은 새 버전에서 다를 수 있다**.

## 그림으로 보기
```mermaid
flowchart LR
  A["0.18: from_pandas + validator.expect_*<br/>즉시 결과"] --> B["1.0(2024-08-28): Validator 워크플로 제거"]
  B --> C["BatchDefinition · ValidationDefinition ·<br/>Expectation Bindings"]
```
```mermaid
flowchart TD
  O["옛 방식 코드"] --> Q{"유지보수·탐색용?"}
  Q -->|"예"| K["0.18 유지"]
  Q -->|"아니오"| N["새 방식으로 이관"]
```

## 예시
```python
# 0.18 옛 스타일 (이 사이트의 실험 코드)
v = gx.from_pandas(df)
r = v.expect_column_values_to_not_be_null("a")
print(r.success, r.result)
```
- 업무 장면: 사내 파이프라인이 0.18을 쓰는지 1.x를 쓰는지 먼저 확인하고, 옛 스타일 코드가 얼마나 있는지 세어 이관 일정을 잡는다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| Validator(옛) | 규칙을 객체에 바로 호출·시험 |
| BatchDefinition(1.0) | 배치를 정의해 검증에 연결 |
| 체크포인트의 validations(옛) | 배치 요청+스위트 짝 목록 |
| Expectation Bindings(1.0) | BatchDefinition·ValidationDefinition 연결 |

## 더 읽을거리
- [Changes to know for GX Core 1.0 (GX 블로그, 2024-08-28)](https://greatexpectations.io/blog/changes-to-know-for-gx-core-1-0/) — 제거·변경 항목(직접 읽음).
