# 에이전트 친화 API 링크

> AI 에이전트가 API를 쓸 때 **응답에 "다음에 할 수 있는 일"과 "다음 페이지"를 링크·안내로 담아 주면** 모델이 URL을 지어내거나 규칙을 추측하지 않고 안전하게 이어서 행동한다. HATEOAS를 에이전트에 적용한 아이디어다.

## 쉽게 말하면
처음 가는 건물에서 안내 데스크가 "다음은 3층 B실로 가세요"라고 알려 주면 길을 헤매지 않는다. 안내가 없으면 사람은 지도를 외워야 하고, 에이전트는 **지어낸 길**로 가다 막힌다.

## 자세히
(Anthropic "Writing effective tools for agents"와 Fowler의 Richardson Maturity Model, GitHub 페이지네이션 문서를 2026-12-14에 읽었다. 에이전트 링크 설계는 이 지도의 해석이다.)
- **Anthropic의 도구 원칙(글)**
  1. **의미 있는 맥락 반환**: 에이전트는 암호 같은 식별자(UUID)보다 **자연어 식별자**를 더 잘 다룬다. 글은 임의 영숫자 UUID를 의미 있는 말로 바꾸자 검색 정밀도가 좋아졌다고 말한다.
  2. **토큰 효율**: 큰 응답은 **페이지네이션·필터링·범위 선택·잘라내기**와 합리적 기본값으로 제한하고, 자를 때는 **더 효율적인 후속 호출로 안내**한다.
  3. **오류 메시지는 행동 가능하게**: 불투명한 코드나 트레이스백 대신 구체적 지침.
  4. 도구는 **적게, 고영향 워크플로에 맞춰** 만들고 다단계 작업을 하나로 합친다(예: `schedule_event` 하나가 사용자 목록·일정 목록·일정 생성을 대체).
- **링크가 하는 일(해석)**
  | 기능 | 에이전트에 주는 이점 |
  |---|---|
  | `next` 링크 | 다음 페이지를 URL 조립 없이 호출([페이지네이션 링크](#pagination-links)) |
  | 상태별 동작 링크 | 지금 가능한 작업만 노출([상태별 링크](#links-by-resource-state)) |
  | 오류 응답의 "다음 단계" 링크 | 실패 뒤 복구 경로 안내 |
  | 관련 자원 링크 | 불필요한 탐색 호출 감소 |
- **설계 팁(제안)**
  1. 링크에 **사람이 읽을 수 있는 설명**(`rel`, `title`)을 붙인다.
  2. 링크는 **완전한 URL이나 도구 호출 형태**로 줘서 모델이 조립하지 않게 한다.
  3. 응답이 길어지면 요약 + 상세 링크로 나눈다(`response_format` 같은 옵션도 방법).
  4. 링크가 곧 권한은 아니다. 서버가 항상 검증한다.
- **한계**: 링크 형식은 표준이 없으며(Azure 문서) 모델이 링크 구조를 이해하도록 도구 설명에 규칙을 적어야 한다.

## 그림으로 보기
```mermaid
flowchart TD
  A["에이전트 호출"] --> R["응답: 결과 + links[next, detail, cancel]"]
  R --> D{"다음 행동 선택"}
  D --> N["next 링크 호출"]
  D --> E["detail 링크 호출"]
```
```mermaid
flowchart LR
  X["링크 없음"] --> X1["URL 추측·환각 위험"]
  Y["링크 제공"] --> Y1["안내된 경로만 호출"]
```

## 예시
```json
{
  "results": [{"name":"2026 Q3 보고서","id":"doc_81"}],
  "truncated": true,
  "links": [
    {"rel":"next_page","tool":"search_docs","args":{"cursor":"c2"}},
    {"rel":"open","tool":"read_doc","args":{"id":"doc_81"}}
  ],
  "hint": "상세 내용은 read_doc을 호출하세요."
}
```
- 교육 소재: "AI에게 지도 대신 이정표를 준다"는 도구 설계 원칙.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| HATEOAS 링크 | REST 응답의 다음 동작 안내 |
| 도구 호출 힌트 | 에이전트용 다음 도구·인자 안내 |
| 함수 호출 스키마 | 호출 가능한 도구 목록(사전 정의). 링크는 응답 속 동적 안내 |

## 더 읽을거리
- [Writing effective tools for agents (Anthropic)](https://www.anthropic.com/engineering/writing-tools-for-agents) — 토큰 효율, 의미 있는 맥락, 오류 메시지(직접 읽음).
- [Using pagination in the REST API (GitHub Docs)](https://docs.github.com/en/rest/using-the-rest-api/using-pagination-in-the-rest-api) — Link 헤더(직접 읽음).
