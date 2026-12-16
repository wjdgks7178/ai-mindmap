# 코멘트 심각도 표시

> 코드·문서 리뷰 코멘트 앞에 **`nitpick`·`suggestion`·`issue`·`note` 같은 라벨과 `(blocking)`·`(non-blocking)` 표시**를 붙여, 작성자가 "꼭 고쳐야 하는지"를 바로 알게 하는 관례(Conventional Comments).

## 쉽게 말하면
교정부호가 있는 교정지처럼, 빨간 줄이 "꼭 고칠 것"인지 "취향 제안"인지 구분되면 받는 사람이 우선순위를 바로 정할 수 있다. AI 리뷰어가 코멘트를 줄 때도 같은 표시를 쓰면 사람이 덜 지친다.

## 자세히
*Conventional Comments*(conventionalcomments.org, 열람 2026-12):
- **형식**: `라벨 (장식): 제목` 한 줄 + 선택적 토의(이유·다음 단계). 사람과 기계가 모두 읽기 쉽다.
- **라벨**: `praise`(진짜 칭찬) / `nitpick`(사소한 취향, 본질적으로 비차단) / `suggestion`(구체적 개선과 이유) / `issue`(구체적 문제, 가능하면 suggestion과 짝) / `todo`(작지만 필요한 변경) / `question`(확신 없는 우려) / `thought`(비차단 아이디어) / `chore`(수락 전 필수 작업) / `note`(항상 비차단, 알아 둘 점).
- **장식(괄호)**: `(non-blocking)`(수락을 막지 않음), `(blocking)`(해결 전 수락 불가), `(if-minor)`(변경이 사소할 때만 반영). 조직이 장식을 추가할 수 있으나 읽기 쉽게 **적게** 유지하라고 한다.
- **심각도 표현**: 문서 자체에 "Nit·Optional·FYI" 같은 심각도 3단계는 없다(위 라벨·장식의 조합으로 표현). 3단계 표는 이 지도의 제안: Nit=`nitpick (non-blocking)`, Optional=`suggestion (non-blocking)`, FYI=`note`.
- **AI 코드 리뷰에서 효과(제안)**: AI 리뷰어 프롬프트에 형식을 지정하면 ① 사람이 차단/비차단을 빠르게 구분 ② 자동 도구가 `blocking` 개수로 병합 가능 여부 판단 ③ 수정 에이전트가 `issue`부터 처리.
- 한계: 라벨이 많으면 오히려 복잡하다. 팀이 쓸 라벨 5~6개로 줄이는 것을 권장(제안).

## 그림으로 보기
```mermaid
flowchart LR
  C["코멘트"] --> L["라벨: issue·suggestion·nitpick·note"]
  C --> D["장식: blocking·non-blocking"]
  L --> P["우선순위 판단"]
  D --> P
```
```mermaid
flowchart TD
  B["blocking issue"] -->|"해결 전 병합 불가"| X["병합 보류"]
  N["non-blocking nitpick"] --> Y["선택 반영"]
```

## 예시
```
nitpick (non-blocking): 변수명 `d`보다 `deadline`이 읽기 쉬울 듯해요.
issue (blocking): 이 쿼리는 문자열 포맷으로 만들어져 SQL 주입 위험이 있습니다. 매개변수화 쿼리로 바꿔 주세요.
```
- 교육 활용: AI 코드 리뷰 결과를 라벨로 분류해 우선순위를 정하는 실습.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| Conventional Comments | 코멘트 라벨·장식 표준 |
| [Nit 코멘트](#nit-comments) | 선택 사항 표시의 한 관례 |
| 리뷰 승인 정책 | 병합 조건(승인 수 등) |
| 린트 | 자동 규칙 검사 |

## 더 읽을거리
- [Conventional Comments](https://conventionalcomments.org/) — 라벨·장식 정의.
