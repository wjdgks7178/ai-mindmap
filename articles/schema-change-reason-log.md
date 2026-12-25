# 스키마 변경 사유 기록

> 스키마(데이터 규칙)를 바꿀 때 **무엇을·왜·누가 승인해·어떤 경보 때문에** 바꿨는지를 커밋 메시지나 별도 기록에 남기는 일이다. 몇 달 뒤 "왜 이 필드가 허용되지?"를 추측하지 않게 해 준다.

## 쉽게 말하면
계약서 개정본에 "어느 조항을 왜 고쳤는지" 한 줄이 없으면 나중에 아무도 이유를 모른다. 변경 사유는 코드보다 오래 남는 지식이다.

## 자세히
- **왜 이유를 남기나(ADR 사이트, 직접 읽음)**: 아키텍처 결정 기록(ADR)은 결정과 그 **근거·절충·결과**를 남겨 나중에 이해할 수 있게 한다. 기록 모음은 프로젝트의 결정 로그가 된다. 스키마 변경도 "정당화된 설계 선택"이므로 같은 원리를 적용할 수 있다(ADR의 대상은 아키텍처 결정이며, 스키마에 적용하는 것은 이 지도의 확장).
- **커밋 메시지 형식(Conventional Commits 1.0.0, 직접 읽음)**: `<type>[scope]: <description>` + 선택 본문 + 선택 **푸터**(git trailer 규칙: `Reviewed-by`, `Refs: #123` 등). `feat`→SemVer MINOR, `fix`→PATCH, 호환성을 깨는 변경은 `!` 또는 `BREAKING CHANGE:` 푸터 → MAJOR. 한 커밋에는 한 종류의 변경이 이상적이다.
- **스키마 변경에 옮기면(제안)**
  ```
  fix(schema)!: payment_type 도메인에서 'Cash' 제거

  사유: 2026-12-18 경보 'Unexpected string values' 해소를 위해
  결제 수단 코드 체계 개편(v2) 이후 'Cash'는 'CASH_ON_DELIVERY'로 대체됨
  영향: 학습 파이프라인 A·B, 최근 7일 재검증 이상 0건

  Reviewed-by: data-governance-team
  Refs: #482
  ```
  - 완화인지 강화인지, 호환성을 깨는지(`!`)를 앞에서 알린다.
  - 사유 본문에 *경보 링크·원인·기대된 변화인지*를 쓴다.
  - 승인자는 푸터에, 관련 이슈는 `Refs`에.
- **TFDV 맥락**: 경보가 *기대된 변화*면 스키마를 고치고(도메인 추가 등), 오류면 데이터를 고친다([스키마 변경 PR 리뷰](#schema-change-pr-review)). 어느 쪽이든 판단 근거를 기록하는 것이 목적이다.
- **쓰는 법 팁**: 템플릿(commit template·PR 템플릿)으로 "경보 / 원인 / 영향 / 승인자" 칸을 강제, 자동 변경 이력(CHANGELOG) 생성에 활용.
- **함정**: "스키마 수정" 같은 모호한 메시지, 사유 없이 승인만 남기기, 기록이 코드와 다른 곳에 있어 연결이 끊김.

## 그림으로 보기
```mermaid
flowchart LR
  A["경보"] --> B["변경 결정"]
  B --> C["커밋 메시지<br/>type·사유·영향·승인자"]
  C --> D["이력 조회·CHANGELOG"]
```
```mermaid
flowchart TD
  M["커밋 메시지"] --> T["type(scope)!: 요약"]
  M --> Bo["본문: 사유·영향"]
  M --> F["푸터: Reviewed-by·Refs"]
```

## 예시
- 분기 감사 때 `git log -- schemas/` 로 최근 변경의 사유를 훑어 근거 없는 완화 변경이 있는지 본다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 변경 사유 기록 | 왜 바꿨는지(근거) |
| 변경 이력(diff) | 무엇이 바뀌었는지 |
| ADR | 결정 단위의 별도 문서 |
| [스키마 변경 PR 리뷰](#schema-change-pr-review) | 변경을 승인하는 절차 |

## 더 읽을거리
- [Conventional Commits 1.0.0](https://www.conventionalcommits.org/en/v1.0.0/) — 커밋 구조·BREAKING CHANGE·푸터(직접 읽음).
- [Architectural Decision Records (adr.github.io)](https://adr.github.io/) — 결정 근거 기록의 원리(직접 읽음).
