# 도구를 코드 파일로 노출

> MCP 서버의 도구들을 **파일 시스템의 코드 파일 트리**로 보여 주는 방식. 에이전트는 모든 도구 정의를 한꺼번에 받는 대신 **폴더를 둘러보고 필요한 도구 파일만 읽는다.** Anthropic은 이 접근으로 토큰 사용을 15만에서 2천으로 줄였다고(98.7%) 주장한다.

## 쉽게 말하면
도서관에서 책 전체 목록을 한 번에 외우게 하는 대신, **서가 번호를 따라 걸어가 필요한 책만 꺼내 읽게** 하는 것이다. 도구가 수백 개여도 오늘 쓸 몇 권만 펼치면 된다.

## 자세히
(Anthropic 엔지니어링 글 "Code execution with MCP for efficient agents"를 2026-12-18에 직접 읽음)
- **구조**: MCP 서버를 직접 호출 도구로 모두 로딩하지 않고 **파일 시스템 트리의 코드**로 제시한다. 글의 예: `./servers/google-drive/getDocument.ts`. 서버별 폴더 아래에 도구별 파일이 있다.
- **사용법**: 에이전트가 **디렉터리를 나열**(`ls`)해 어떤 서버·도구가 있는지 보고, **필요한 도구 파일만** 읽는다. 읽은 뒤 그 함수를 호출하는 코드를 작성해 실행 환경에서 돌린다.
- **효과(글의 주장)**: 도구 정의를 미리 전부 싣는 비용이 사라져 토큰이 **15만 → 2천(98.7% 절감)**. 도구가 많을수록 이득이 크다. 숫자는 글의 특정 시나리오 기준이다.
- **함께 쓰는 장치**: [search_tools 상세도 파라미터](#search-tools-detail-level)로 이름만·이름과 설명·전체 스키마 중 필요한 수준만 로딩. 큰 데이터는 [중간 결과 우회](#intermediate-result-bypass).
- **스킬과의 연결**: 에이전트가 만든 유용한 코드를 파일로 저장해 `SKILL.md`와 함께 **재사용 스킬**로 남길 수 있다.
- **대가**: 에이전트가 쓴 코드를 실행하려면 샌드박스·자원 제한·모니터링이 필요하다.
- **해석**: 사실상 "도구 설명서를 책장에 꽂아 두고 필요할 때 꺼내 읽는" 점진적 공개(progressive disclosure) 설계이며, 에이전트가 이미 잘하는 파일 탐색 능력을 활용한다.

## 그림으로 보기
```mermaid
flowchart TD
    R["servers/"] --> G["google-drive/"]
    R --> S["salesforce/"]
    G --> G1["getDocument.ts"]
    G --> G2["listFiles.ts"]
    S --> S1["updateRecord.ts"]
    A["에이전트"] -->|"ls로 둘러보기"| R
    A -->|"필요한 파일만 읽기"| G1
```
```mermaid
flowchart LR
    X["기존: 도구 정의 전부 로딩<br/>15만 토큰"] --> Y["파일 트리 + 필요한 것만 읽기<br/>2천 토큰"]
```

## 예시
```ts
// servers/google-drive/getDocument.ts 를 읽은 뒤 에이전트가 쓰는 코드
import { getDocument } from "./servers/google-drive";
const doc = await getDocument({ documentId: "abc123" });
```
- MCP 서버 20개를 연결한 에이전트가 "드라이브 문서 하나 읽기"에는 google-drive 폴더만 열어 본다.
- 교육 포인트: 도구가 많은 에이전트 설계에서 "모든 것을 미리 알려 주지 않고 찾아 쓰게 한다"는 원칙. 사람이 매뉴얼 전체를 외우지 않고 목차로 찾는 것과 같다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 도구를 코드 파일로 노출 | 파일 트리 탐색으로 필요한 도구만 로딩 |
| [search_tools](#search-tools-detail-level) | 검색 도구로 정의를 단계적으로 조회 |
| [점진적 도구 탐색](#progressive-tool-discovery) | 이 둘을 포괄하는 상위 설계 |
| MCP 직접 도구 호출 | 도구 정의를 컨텍스트에 모두 싣는 기본 방식 |

## 더 읽을거리
- [Code execution with MCP for efficient agents (Anthropic)](https://www.anthropic.com/engineering/code-execution-with-mcp) — 파일 트리 구조, 98.7% 절감 주장, 스킬 저장을 확인.
