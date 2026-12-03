# 검증 결과의 개인정보

> 데이터 검증 도구는 규칙을 어긴 **실제 값의 예시**를 결과 파일과 보고서에 담는다. 그 값이 이메일·전화번호 같은 개인정보면 **검증 결과 자체가 개인정보 유출 경로**가 된다.

## 쉽게 말하면
불량품 검사 보고서에 "불량이 난 실제 상자의 사진"을 붙여 놓으면 편리하지만, 상자 안에 고객 물건이 들어 있다면 보고서가 고객 정보를 퍼뜨린다. 검증 결과에 위반 값 샘플을 보여 주는 것이 바로 그 사진이다.

## 자세히
(Great Expectations 0.18.22 pandas 백엔드에서 글쓴이가 `result_format`별로 직접 실행해 확인했다. 최신 GX는 다를 수 있다.)
- **직접 실험**: 이메일 열 `["a@x.com","bad-email","kim@corp.kr","010-1234-5678"]`에 이메일 정규식 규칙을 걸어 `result_format`을 바꿔 가며 실행했다. 위반 2건(`bad-email`, `010-1234-5678`)이 나왔고 결과는 다음과 같았다.
  - `BOOLEAN_ONLY`: 결과 필드가 **비어 있음**(성공 여부만).
  - `BASIC`: `unexpected_count` 2와 **`partial_unexpected_list: ['bad-email', '010-1234-5678']`** — 실제 값이 들어간다.
  - `SUMMARY`: 위에 더해 `partial_unexpected_index_list: [1, 3]`.
  - `COMPLETE`: 위에 더해 **`unexpected_list`와 `unexpected_index_list`**(위반 값 전체와 행 번호).
  즉 **기본 수준인 BASIC부터 위반 값이 결과 JSON에 들어가고**, COMPLETE는 전체 목록이 남는다. 이 결과가 파일·Data Docs·로그·알림으로 퍼지면 전화번호 같은 개인정보가 함께 퍼진다.
- **왜 위험한가(해석)**: 위반 값은 "형식이 틀린 값"이라 오히려 **사용자가 잘못 넣은 민감 값**(이메일 칸에 전화번호)일 가능성이 크다. 결과 파일은 검증 설정이 아닌 **데이터의 사본**으로 취급해야 한다. Data Docs에 보이는 값은 [Data Docs 배포](#gx-data-docs-hosting)에서 본 접근 통제 경고와 직결된다.
- **완화 방법(해석, 일부는 위 실험으로 확인)**: ① 민감 열은 `result_format`을 **`BOOLEAN_ONLY`**로(직접 확인: 값이 안 남음) ② 필요하면 **행 번호만**(index 목록)으로 원본 DB에서 직접 조회(수준에 따라 값 목록도 함께 나오므로 해당 수준의 출력을 확인) ③ 검증 **전에** 민감 값을 해시·마스킹([마스킹 후 검증](#mask-before-validate)) ④ 결과 저장소와 Data Docs의 **접근 제한·보존 기간**([검증 결과 보존 기간](#results-retention-policy)) ⑤ 알림 메시지에는 값 대신 개수·비율만.
- **원칙**: 데이터 최소화 — 목적(품질 점검)에 필요한 만큼만 남긴다. 값 대신 **비율과 개수**만으로도 대부분의 경보는 충분하다.
- **한계**: 이 실험은 pandas 백엔드의 동작이며 SQL·Spark나 다른 GX 버전에서는 필드 이름·기본값이 다를 수 있다.

## 그림으로 보기
```mermaid
flowchart LR
  D["데이터(이메일 열)"] --> V["검증"]
  V --> R["결과 JSON<br/>위반 값 샘플 포함"]
  R --> F["파일·Data Docs·로그·알림"]
  F --> P["개인정보 확산 위험"]
```
```mermaid
flowchart TD
  N["result_format 수준"] --> B1["BOOLEAN_ONLY: 값 없음"]
  N --> B2["BASIC: partial_unexpected_list"]
  N --> B3["SUMMARY: + 행 번호"]
  N --> B4["COMPLETE: + 전체 위반 목록"]
```

## 예시
```python
# 민감 열: 값이 결과에 남지 않게 BOOLEAN_ONLY
r = v.expect_column_values_to_match_regex("email", EMAIL_RE, result_format="BOOLEAN_ONLY")
print(r.success, r.result)     # False, {}  (값 없음)
```
- 업무 장면: 고객 연락처 검증 결과를 팀 대시보드에 올리기 전에, 위반 값 샘플이 결과에 들어가지 않게 설정하고 개수·비율만 올린다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 검증 결과의 개인정보 | 결과 파일에 위반 값 샘플이 남는 문제 |
| [마스킹 후 검증](#mask-before-validate) | 검증 전에 값을 가려 문제를 줄임 |
| [Data Docs 접근 통제](#data-docs-access-control) | 결과를 보는 사람 제한 |
| [결과 보존 기간](#results-retention-policy) | 결과를 얼마나 오래 두나 |

## 더 읽을거리
- [Result format (GX 0.18)](https://docs.greatexpectations.io/docs/0.18/reference/learn/expectations/result_format/) — `result_format` 수준과 필드(앞 노드에서 직접 읽음).
