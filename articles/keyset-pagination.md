# 키셋 페이지네이션

> 목록을 나눠 줄 때 "앞의 N개를 건너뛰어라(OFFSET)" 대신 **"마지막으로 본 항목의 키보다 뒤의 것만 줘"** 라고 요청하는 방식. 깊은 페이지에서도 빠르고 중간에 데이터가 바뀌어도 항목이 중복되거나 어긋나지 않는다. 시크(seek) 방식이라고도 한다.

## 쉽게 말하면
책에서 "113쪽을 펴라"(OFFSET)는 앞 쪽수를 세어야 하지만, "내가 꽂아 둔 책갈피 다음부터 읽어라"(키셋)는 책갈피 위치만 알면 된다. 앞에 쪽이 끼어 들어가도 책갈피는 어긋나지 않는다.

## 자세히
(Use The Index, Luke의 "We need tool support for keyset pagination"와 MCP 사양의 Pagination 절(2025-06-18판)을 2026-12-13에 읽었다. 글은 다중 정렬 열의 행 값 비교 문법과 인덱스 요건은 다루지 않았다.)
- **OFFSET이 느린 이유(글)**: OFFSET은 건너뛸 **행 수만** 알 뿐 다른 맥락이 없어, DB가 건너뛰는 행을 **디스크에서 읽어 정렬한 뒤에야** 다음 행을 보낼 수 있다. 깊은 페이지일수록 비용이 커진다. 또 페이지를 가져오는 사이 행이 삽입되면 **결과가 밀려 중복**이 생긴다. "본 행 수로 건너뛴다는 발상은 틀렸다"고 글은 말한다.
- **키셋 방식(글)**: 정렬된 결과이므로 **마지막으로 본 행 뒤의 행만 거르면** 된다.
  ```sql
  SELECT ... FROM ...
   WHERE ... AND id < ?last_seen_id
   ORDER BY id DESC
   FETCH FIRST 10 ROWS ONLY
  ```
  글은 이 방식이 **밀림 문제를 해결하고 OFFSET보다 더 빠르다**고 한다.
- **여러 열로 정렬할 때(글)**: "더 흥미로워지지만 아이디어는 같다." 정렬 열이 겹칠 수 있으면 고유한 열(보통 id)을 마지막 정렬 키로 포함해야 순서가 확정된다(일반 원칙).
- **한계(글)**: **임의의 페이지로 바로 이동할 수 없다.** 무한 스크롤에서는 문제가 아니다. 뒤로 가기(양방향)는 글에서 다루지 않았다. 또 스택 전체가 영향을 받는다: 페이지 번호 대신 **키셋(여러 열일 수 있음)을 서버에 넘겨야 한다.**
- **MCP 사양의 페이지네이션(공식 사양)**: MCP는 번호 페이지 대신 **불투명(opaque) 커서**를 쓴다. 서버가 `nextCursor`를 주고 클라이언트가 다음 요청에 `cursor`로 돌려보낸다. 서버는 **안정적인 커서를 제공**해야 하고(SHOULD), 클라이언트는 커서를 **파싱·수정·세션 간 저장하지 말아야 한다**(MUST NOT). 잘못된 커서는 오류 코드 −32602다. 커서 안에 마지막 키를 인코딩하는 방식이 키셋 페이지네이션과 잘 맞는다(해석). 지원 연산은 `resources/list`, `resources/templates/list`, `prompts/list`, `tools/list`이다.

## 그림으로 보기
```mermaid
flowchart LR
  A["1페이지: 마지막 id=100"] --> B["다음 요청: id < 100 부터 10개"]
  B --> C["마지막 id=90"] --> D["다음 요청: id < 90 부터"]
```
```mermaid
flowchart TD
  O["OFFSET: 앞 행을 읽고 버림"] --> S["깊을수록 느림·중복 위험"]
  K["키셋: 마지막 키 뒤만 조회"] --> F["일정한 속도·밀림 없음"]
```

## 예시
```sql
-- 1페이지
SELECT id, title FROM posts ORDER BY id DESC LIMIT 10;
-- 마지막 항목 id가 100이면 2페이지
SELECT id, title FROM posts WHERE id < 100 ORDER BY id DESC LIMIT 10;
```
- MCP 서버가 도구 목록을 돌려줄 때 `nextCursor`에 마지막 id를 인코딩해 넣어 두면 클라이언트는 그 값을 그대로 돌려보내기만 하면 된다.
- 교육 소재: 100만 행 테이블에서 OFFSET 900000과 키셋의 실행 계획·시간을 비교해 보기.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [MCP 페이지네이션](#mcp-pagination) | 커서 규칙 자체. 키셋은 커서를 DB에서 구현하는 한 방법 |
| [커서 vs 오프셋](#cursor-vs-offset-pagination) | 두 방식의 비교 개념 |
| [커서 안정성](#mcp-cursor-stability) | 데이터가 바뀌어도 커서가 어긋나지 않게 하는 설계 |
| OFFSET/LIMIT | 단순하지만 깊은 페이지에서 느리고 중복 위험 |

## 더 읽을거리
- [We need tool support for keyset pagination (Use The Index, Luke)](https://use-the-index-luke.com/no-offset) — OFFSET 문제와 키셋 방식(직접 읽음).
- [MCP 사양: Pagination](https://modelcontextprotocol.io/specification/2025-06-18/server/utilities/pagination) — 불투명 커서와 구현 지침(직접 읽음).
