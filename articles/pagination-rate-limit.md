# 페이지네이션과 속도 제한

> 큰 목록은 API가 **한 번에 일부(페이지)만** 내려주고, 짧은 시간에 너무 많이 호출하면 **429 Too Many Requests**로 막는다. 둘 다 API를 안정적으로 쓰려면 알아야 하는 기본 규칙이다.

## 쉽게 말하면
도서관에서 책 1,600권을 한꺼번에 빌려 주지 않고 30권씩 카트에 나눠 주는 것이 페이지네이션이다. 그리고 "1분에 몇 번까지만 창구에 오세요"라는 안내가 속도 제한이다. 어기면 잠시 창구가 닫힌다.

## 자세히
(GitHub REST API 페이지네이션 문서, MDN 429 문서 기준)
- **페이지네이션**: GitHub 예에서 이슈 요청은 1,600개 이상 중 **30개만** 돌려준다(기본). `per_page`로 조절하고 대부분 엔드포인트의 **최대는 100**이며 초과하면 조용히 최대로 줄여 기대보다 적게 올 수 있다. 응답의 `link` 헤더에 `prev`, `next`, `first`, `last` URL이 들어 있어(없는 링크도 있음, 예: 첫 페이지의 `prev`) `next`가 없을 때까지 따라가면 전부 받는다. 엔드포인트에 따라 `page`, `before`/`after`, `since` 같은 매개변수를 쓴다.
- **계산**: 1,600개를 30개씩이면 54번, 100개씩이면 16번 호출 — `per_page`를 키우면 호출 수가 줄어 속도 제한에도 유리하다.
- **속도 제한(429)**: 클라이언트가 주어진 시간 동안 너무 많은 요청을 보냈다는 뜻(RFC 6585 §4). 서버 전체 또는 자원별로, 보통 IP 기준이지만 인증된 사용자·앱 기준일 수도 있다. 응답에 **`Retry-After`** 헤더가 있으면 그 시간(초 또는 HTTP 날짜) 뒤에 재시도하라는 뜻이다. MDN 예: `Retry-After: 3600`은 60분 후 허용.
- **재시도 코드 골격**(MDN): 429면 `Retry-After`(없으면 1초)만큼 기다린 뒤 최대 N번 다시 시도. 이 예는 헤더가 *초 단위*라고 가정하며 날짜 형식은 처리하지 않는다.
- **지수 백오프(일반 관행)**: 대기 시간을 1, 2, 4, 8, 16, 32, 60초(상한)처럼 늘린다 — 위 수열은 직접 계산. 서버가 `Retry-After`를 주면 그 값을 우선한다.
- **AI 코드의 흔한 문제**: AI가 쓴 데이터 수집 코드가 첫 페이지만 가져오고 끝나거나, 429를 무시하고 무한 반복해 계정이 차단되는 경우. "모든 페이지를 순회하는가", "429를 처리하는가"를 점검한다.
- 관련: 프론트엔드에서 호출하면 키 노출 위험이 있으니 [프론트엔드 비밀 노출](#frontend-secret-exposure) 참고.

## 그림으로 보기
```mermaid
flowchart LR
    R1["요청 page=1"] --> L["link 헤더: next"] --> R2["요청 page=2"] --> L2["next 없음"] --> D["전체 수집 완료"]
```

```mermaid
flowchart TD
    C["요청 전송"] --> S{"429?"}
    S -->|"아니오"| OK["처리"]
    S -->|"예"| W["Retry-After만큼 대기"]
    W --> C
```

## 예시
```python
import time, requests
url = "https://api.github.com/repos/octocat/Spoon-Knife/issues?per_page=100"
items = []
while url:
    r = requests.get(url)
    if r.status_code == 429:
        time.sleep(int(r.headers.get("Retry-After", 1))); continue
    items += r.json()
    url = r.links.get("next", {}).get("url")
```
(구조를 보여 주는 예이며 직접 실행하지 않았다.)
- 교육 포인트: "엑셀에 1,600줄을 붙이려고 30줄씩 54번 복사"를 자동화하는 것이 페이지네이션 순회.

## 헷갈리는 것과 비교
| 개념 | 하는 일 |
|---|---|
| 페이지네이션 | 큰 결과를 나눠서 받기 |
| 속도 제한(429) | 호출 빈도 제한 |
| `Retry-After` | 서버가 알려 주는 재시도 대기 시간 |
| 백오프 | 실패 때 대기 시간을 점점 늘림 |

## 더 읽을거리
- [GitHub Docs: Using pagination in the REST API](https://docs.github.com/en/rest/using-the-rest-api/using-pagination-in-the-rest-api) — `per_page`, `link` 헤더.
- [MDN: 429 Too Many Requests](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/429) — 의미, `Retry-After`, 재시도 코드.
