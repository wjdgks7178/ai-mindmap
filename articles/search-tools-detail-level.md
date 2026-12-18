# search_tools 상세도 파라미터

> 도구가 많은 에이전트를 위해 **도구를 검색하는 전용 도구(`search_tools`)**를 두고, 검색 결과의 **상세 수준**을 선택하게 하는 파라미터. Anthropic 글이 제시한 단계는 ① 이름만 ② 이름과 설명 ③ 전체 스키마이다. 필요한 만큼만 컨텍스트에 싣는 **점진적 공개**의 한 방식이다.

## 쉽게 말하면
식당 메뉴판을 처음엔 **요리 이름만** 훑어보고, 관심 가는 몇 개는 **설명까지** 읽고, 주문할 것만 **재료·조리법 전체**를 확인하는 순서와 같다. 처음부터 모든 요리의 레시피를 다 펼쳐 놓으면 책상이 가득 찬다.

## 자세히
(Anthropic 엔지니어링 글 "Code execution with MCP for efficient agents"를 2026-12-18에 직접 읽음. 이 글에서 확인한 것은 단계 이름과 목적까지이며 구체 파라미터 이름은 글에 예시로 적혀 있다는 보장은 없다)
- **문제**: 수백 개의 도구 정의를 미리 전부 싣는 것은 컨텍스트를 크게 낭비한다.
- **해법**: `search_tools` 같은 도구를 두고 **상세 수준 파라미터**로 **이름만 / 이름+설명 / 전체 스키마**를 고르게 한다. 에이전트가 정의를 **필요할 때(on demand)** 불러온다.
- **작동 흐름(해석)**: ① 키워드로 `search_tools("calendar", detail="name")` → 후보 이름 목록 ② 유망한 2~3개에 `detail="description"` ③ 최종 선택한 1개에 `detail="schema"` → 호출 코드 작성.
- **효과**: 글은 도구를 파일 트리와 함께 점진 공개하는 접근으로 토큰이 15만 → 2천(98.7% 절감)으로 줄었다고 주장한다(저자 측 수치, 특정 시나리오).
- **설계 선택**: 기본 상세도를 이름 또는 설명으로 두고, 스키마는 요청 시에만 반환. 검색은 이름·설명 키워드, 카테고리, 임베딩 유사도 등으로 구현할 수 있다(구현 선택은 서버 몫).
- **주의**: 상세도가 너무 낮으면(이름만) 도구를 오선택할 수 있어, 설명 품질이 중요하다 → [도구 설명 쓰기](#tool-description-writing).

## 그림으로 보기
```mermaid
flowchart TD
    A["에이전트: search_tools(키워드)"] --> L1["1단계: 이름만"]
    L1 --> L2["2단계: 이름 + 설명"]
    L2 --> L3["3단계: 전체 스키마"]
    L3 --> U["코드에서 도구 호출"]
```
```mermaid
flowchart LR
    X["도구 300개 정의 전부 로딩"] --> BIG["컨텍스트 낭비"]
    Y["search_tools로 필요한 것만"] --> SMALL["컨텍스트 절약"]
```

## 예시
```text
search_tools(query="캘린더", detail="name")
  → ["calendar_list_events", "calendar_create_event", ...]
search_tools(query="calendar_create_event", detail="schema")
  → { 전체 입력 스키마 }
```
- 사내 시스템 150개를 연결한 비서 에이전트가 "휴가 신청"에 해당하는 도구만 단계적으로 찾아 호출.
- 교육 포인트: "AI에게도 목차 → 요약 → 본문 순서로 정보를 준다"는 정보 설계 원칙.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| search_tools | 도구를 **검색**해 정의를 단계적으로 반환 |
| [도구를 코드 파일로 노출](#tools-as-code-files) | 도구를 **파일 트리**로 두고 탐색 |
| [점진적 도구 탐색](#progressive-tool-discovery) | 둘을 포함하는 상위 설계 |
| 도구 선택 라우팅 | 모델이 많은 도구 중 고르는 일(정의가 로딩된 뒤의 문제) |

## 더 읽을거리
- [Code execution with MCP for efficient agents (Anthropic)](https://www.anthropic.com/engineering/code-execution-with-mcp) — `search_tools`와 상세도 단계, 토큰 절감 주장을 확인.
