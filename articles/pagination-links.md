# 페이지네이션 링크

> 결과가 많은 API 응답을 **페이지로 나누고, 다음·이전 페이지의 주소를 응답에 링크로 담아 주는** 방식. 클라이언트는 URL을 직접 조립하지 않고 **링크를 따라가기만** 하면 된다. HATEOAS를 부분 적용한 가장 흔한 형태다.

## 쉽게 말하면
책을 한 번에 다 주는 대신 "1쪽입니다. 다음 쪽은 여기, 마지막 쪽은 여기"라고 책갈피를 같이 건네는 것이다. 읽는 사람은 쪽 번호 계산 없이 책갈피만 따라가면 된다.

## 자세히
(GitHub REST API 문서 "Using pagination in the REST API"를 2026-12-14에 읽었다.)
- **왜 나누나(문서)**: 결과가 많으면 응답을 페이지로 나눈다. 예: 이슈 엔드포인트는 이슈가 1,600개가 넘어도 기본 30개씩 반환한다.
- **파라미터(문서)**: `per_page`(한 페이지 개수, 대부분 최대 100, 더 크게 주면 **오류 없이 조용히 최대로 줄어든다**), `page`(몇 번째 페이지). 일부 엔드포인트는 `before`/`after`나 `since`를 쓴다. 기본값은 엔드포인트마다 다르다.
- **`Link` 헤더(문서)**: 응답이 페이지로 나뉜 경우에만 있으며 `rel` 값이 붙은 URL을 담는다: `next`(다음), `prev`(이전), `first`(첫), `last`(마지막). 일부는 없을 수 있다(첫 페이지에는 `prev`가 없고, 계산할 수 없으면 `last`가 없다). 예:
  ```http
  link: <https://api.github.com/repositories/ID/issues?page=2>; rel="next", <https://api.github.com/repositories/ID/issues?page=N>; rel="last"
  ```
- **모범 사례(문서)**: 페이지 URL을 직접 만들지 말고 **`link` 헤더의 URL을 따라가라.** 엔드포인트마다 파라미터가 다르고, 헤더에는 `per_page` 같은 다른 설정이 이미 반영돼 있다. 스크립트에서는 `octokit.paginate()`가 모든 페이지를 가져와 준다.
- **의미(해석)**: 이것이 [리처드슨 모델](#richardson-maturity-model)의 Level 3 아이디어(링크로 다음 행동 안내)를 가장 단순하게 쓴 사례다. 서버가 페이지 규칙(커서·오프셋)을 바꿔도 링크를 따르는 클라이언트는 깨지지 않는다.
- **에이전트 도구에서(해석)**: 도구가 한 번에 많은 결과를 돌려주면 컨텍스트가 낭비된다([과도한 가져오기](#extraneous-fetching)). 페이지 단위와 "다음 페이지 링크"를 제공하면 모델이 필요한 만큼만 가져온다.

## 그림으로 보기
```mermaid
flowchart LR
  P1["1쪽 + link: next=2쪽, last=N쪽"] --> P2["2쪽 + link: prev, next, first, last"] --> PN["N쪽 + link: prev, first (next 없음)"]
```
```mermaid
flowchart TD
  C["클라이언트"] --> R["요청"]
  R --> H["응답 + Link 헤더"]
  H --> N{"rel=next 있음?"}
  N -- "예" --> R
  N -- "아니오" --> D["끝"]
```

## 예시
```python
url = "https://api.github.com/repos/OWNER/REPO/issues?per_page=100"
while url:
    r = requests.get(url, headers=H)
    handle(r.json())
    url = r.links.get("next", {}).get("url")
```
- 교육 소재: 검색 결과 "다음" 버튼과 같은 구조를 API에서 구현하는 방식.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 오프셋 페이지(`page`) | 쪽 번호로 이동. 중간에 데이터가 바뀌면 중복·누락 가능 |
| 커서 페이지(`before/after`) | 위치 표식으로 이동. 안정적 |
| Link 헤더 | 다음·이전 주소를 알려 주는 표준 방식 |
| [HATEOAS](#hateoas-links) | 링크로 가능한 동작을 안내하는 상위 개념 |

## 더 읽을거리
- [Using pagination in the REST API (GitHub Docs)](https://docs.github.com/en/rest/using-the-rest-api/using-pagination-in-the-rest-api) — per_page, Link 헤더, 모범 사례(직접 읽음).
