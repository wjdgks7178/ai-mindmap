# dry_run 기본값

> 삭제·배포·환불처럼 되돌리기 어려운 도구는 기본 동작을 "실제 실행"이 아니라 "무엇이 일어날지 미리보기"로 두고, 별도의 명시적 확인 뒤에만 실행하게 하는 설계.

## 쉽게 말하면
인쇄 버튼을 누르면 먼저 "미리보기"가 뜨고 "인쇄" 버튼을 한 번 더 눌러야 종이가 나오는 것과 같다. 에이전트가 파괴적 도구를 잘못 부르더라도 첫 호출은 계획만 보여 주므로 사고가 한 단계 늦춰진다.

## 자세히
(출처: 아래 두 블로그를 열어 확인, 2026-12-04. 둘 다 표준이 아닌 개발자 경험 글이라 "커뮤니티 관행"으로 읽는다.)
- **기본 패턴**: 쓰기 도구는 `dry_run=true`가 기본. 첫 호출은 `confirmation_required`와 계획된 변경(전·후 값)만 반환하고 아무것도 바꾸지 않는다. 확인 후 두 번째 호출로 실행.
- **확인을 미리보기에 묶기(WooCommerce MCP 사례)**: `previewId`를 도구 이름·스토어·정렬된 인자의 SHA-256 해시로 만들고, 확인 시 서버가 다시 계산해 다르면 `preview_mismatch`로 거부 → 미리본 것과 다른 인자로 실행되는 것을 막는다. v0.5.0은 대상 레코드 상태 해시도 넣어 그사이 데이터가 바뀌면 `stale_preview`로 거부한다. 한계: 조건부 쓰기가 없어 check-then-write라 경쟁 구간이 완전히 닫히지는 않는다.
- **dry_run 플래그는 잠금이 아니라 제안**: MCP annotation(`readOnlyHint` 등)은 서버→클라이언트 힌트일 뿐이고, 위험한 값은 클라이언트→서버 호출 인자로 들어온다. 그래서 글은 `dry_run`, `target_environment`, `tenant_id`, `confirm`을 **인증된 세션에서 서버가 결정**하고 클라이언트가 보낸 값은 거부·기록하라고 주장한다. 단순 `confirm: true`는 확인으로 치지 않는다.
- **감사 로그**: 호출마다 도구·인자·호출자·결과(`applied`, `dry_run`, `refused` 등)를 한 줄씩 남긴다.
- **확인 프롬프트는 UX**: 사람에게 묻는 것은 권한 부여가 아니다(글의 주장).

## 그림으로 보기
```mermaid
sequenceDiagram
  participant A as 에이전트
  participant S as 서버
  A->>S: 삭제 요청 (기본 dry_run)
  S-->>A: 계획 + previewId (변경 없음)
  A->>S: 확인 + previewId
  S->>S: 인자·상태 해시 재검증
  S-->>A: 실행 결과 / preview_mismatch / stale_preview
```
```mermaid
flowchart TD
  C["쓰기 도구 호출"] --> G{"실행 권한 있는 세션?"}
  G -->|"아니오"| P["미리보기만"]
  G -->|"예"| T{"previewId 일치·최신?"}
  T -->|"예"| X["실행 + 감사 로그"]
  T -->|"아니오"| R["거부"]
```

## 예시
`products_bulk_update_price`: 첫 호출 → "상품 38개 가격 10% 인하, 예시 5건 전→후" 반환. 담당자가 승인하면 같은 인자와 `previewId`로 재호출해 반영.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| dry_run 기본값 | 실행 전 미리보기 단계를 구조화 |
| [실수 방지형 도구 설계](#poka-yoke-tools) | 상위 원칙(틀리기 어렵게) |
| [열거형 파라미터](#enum-parameters) | 값 범위를 제한 |
| [도구 오류 메시지 설계](#tool-error-messages) | 거부 시 복구 안내 |

## 더 읽을거리
- [Your MCP Deploy Tool's dry_run Flag Is a Suggestion, Not a Lock (bex.co)](https://bex.co/blog/2026/09/24/mcp-annotations-server-authoritative-dry-run-gap) — 서버 권한 방식 주장(열어서 확인).
- [Safe write tools for agents (DEV)](https://dev.to/sadrmanesh/safe-write-tools-for-agents-preview-confirm-audit-and-stale-previews-in-a-woocommerce-mcp-server-2c66) — previewId·stale preview·감사 로그 구현(열어서 확인).
