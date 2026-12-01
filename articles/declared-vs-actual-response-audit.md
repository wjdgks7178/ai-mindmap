# 선언과 실제 응답 점검

> 사이트가 robots.txt에 적은 규칙(선언)과 서버가 실제로 돌려주는 응답(집행)이 일치하는지 확인하는 정기 감사. 선언만 있고 집행이 없거나, 선언은 허용인데 서버는 막는 불일치를 찾아낸다.

## 쉽게 말하면
"관계자 외 출입 금지"라는 푯말이 붙은 문이 실제로는 열려 있다면 푯말은 부탁일 뿐이다. 반대로 푯말에 "자유 출입"이라 써 놓고 경비가 막고 있다면 푯말을 믿은 방문자만 곤란해진다. 푯말과 문 상태를 같이 확인해야 한다.

## 자세히
(내가 로컬 서버를 직접 띄워 `urllib.robotparser`로 선언을 읽고 같은 URL에 실제 요청을 보내 본 실험이다. RFC 9309의 "접근 권한 부여가 아니다" 문장은 앞서 열어 확인했다.)
- **실험 설정**: 로컬 서버가 `robots.txt`에 `GPTBot`은 전체 금지, 나머지는 `/private/` 금지로 선언한다. 서버 코드는 `GPTBot`이 `/articles/`를 요청할 때만 403을 돌려주고 `/private/`는 아무 통제도 하지 않는다.
- **결과(직접 실행)**:
  | User-agent | 경로 | 선언 | 실제 응답 | 판정 |
  |---|---|---|---|---|
  | GPTBot | /articles/a | 금지 | 403 | 일치 |
  | GPTBot | /private/x | 금지 | **200** | 불일치(집행 안 됨) |
  | OtherBot | /articles/a | 허용 | 200 | 일치 |
  | OtherBot | /private/x | 금지 | **200** | 불일치(집행 안 됨) |
  네 줄 중 둘이 선언과 다르다. `/private/` 금지는 정직한 크롤러만 지키고 서버는 그대로 열어 둔다. RFC 9309가 말하듯 robots.txt는 접근 통제가 아니므로 실제로 막으려면 인증 같은 응용 계층 통제가 필요하다.
- **감사 절차(제안)**: ① robots.txt를 가져와 파싱 ② 주요 봇 이름(User-agent)과 대표 경로를 조합해 선언 판정 계산 ③ 같은 조합으로 실제 요청(HEAD/GET, 낮은 빈도) ④ 선언과 상태 코드 비교표 ⑤ 불일치를 "집행 안 됨 / 선언 누락 / 오탐 차단"으로 분류 ⑥ 날짜·결과를 기록하고 정기(월·분기) 반복.
- **주의**: 남의 사이트를 이런 방식으로 점검하는 것은 약관과 법규를 확인한 뒤에만, 요청률을 낮춰서 한다. 자기 사이트나 허락받은 사이트에서 하는 것이 원칙이다(제안).
- **수집하는 쪽에서의 해석**: 서버가 200을 준다고 해서 허용된 것이 아니다. 선언이 금지면 따른다. 실제 응답 점검은 선언을 어기려는 용도가 아니라 불일치(예: 허용했는데 막히는 경우)를 알리기 위한 것이다.

## 그림으로 보기
```mermaid
flowchart LR
  R["robots.txt 읽기"] --> D["선언 판정"]
  Q["같은 조합으로 요청"] --> A["실제 응답 코드"]
  D --> C{"비교"}
  A --> C
  C -- 불일치 --> F["집행 안 됨 또는 오탐"]
  C -- 일치 --> O["정상"]
```
```mermaid
flowchart TD
  X["선언: 금지, 응답 200"] --> Y["정직한 봇만 지킴"]
  Y --> Z["실제 보호는 인증으로"]
```

## 예시
```python
import urllib.robotparser as rp, urllib.request
p = rp.RobotFileParser("http://127.0.0.1:8765/robots.txt"); p.read()
declared = p.can_fetch("GPTBot", "http://127.0.0.1:8765/private/x")   # False
req = urllib.request.Request("http://127.0.0.1:8765/private/x", headers={"User-Agent": "GPTBot"})
actual = urllib.request.urlopen(req).status                           # 200
```
- 자기 사이트 관리자가 분기마다 AI 봇 5개 × 대표 경로 10개를 점검해 표로 남긴다.
- 교육: 로컬 서버 실험 코드를 돌려 위 표와 같은 결과가 나오는지 확인하게 한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 선언(robots.txt) | 크롤러에 대한 요청 |
| 집행(서버 응답, WAF) | 실제로 막는 장치 |
| 선언과 실제 응답 점검 | 둘의 일치 여부 확인 |
| [WAF 봇 점수 기반 차단](#waf-bot-score-blocking) | 집행 수단 중 하나 |

## 더 읽을거리
- [RFC 9309: Robots Exclusion Protocol](https://datatracker.ietf.org/doc/html/rfc9309) — robots.txt는 접근 권한 부여가 아니다.
- [Python docs: urllib.robotparser](https://docs.python.org/3/library/urllib.robotparser.html) — 선언 판정 도구.
