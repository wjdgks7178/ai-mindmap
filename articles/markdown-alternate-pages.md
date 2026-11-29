# 마크다운 대체 페이지

> llms.txt 제안은 에이전트가 읽을 만한 페이지마다 같은 URL 뒤에 `.md`를 붙인(또는 확장자를 `.md`로 바꾼) 깨끗한 마크다운 버전을 함께 제공하라고 한다. 광고·내비게이션·자바스크립트가 섞인 HTML을 다시 텍스트로 바꾸는 부정확한 과정을 건너뛰게 해 준다.

## 쉽게 말하면
식당 메뉴판이 사진과 광고로 가득한 전단지라면 외국인 손님은 읽기 어렵다. 같은 메뉴를 글씨만 있는 한 장짜리 종이로 입구에 따로 두면 누구나 금방 읽는다. 그 한 장짜리가 마크다운 대체 페이지다.

## 자세히
(llmstxt.org 제안 문서를 2026-11-29에 직접 읽음. URL 규칙 예는 이 글이 규칙대로 직접 계산한 값.)
- **왜**: HTML 페이지는 내비게이션·광고·자바스크립트로 감싸져 있어 정보를 다시 깨끗한 텍스트로 바꾸기 어렵고 부정확하다. 컨텍스트 창은 커졌지만 웹사이트 전체를 넣기엔 작고 낭비된 토큰은 시간과 비용이다.
- **제안 내용**
  - 사이트 루트 또는 임의 경로에 `/llms.txt` 마크다운 파일을 둔다(간단한 배경, 안내, 상세 마크다운 링크).
  - 에이전트가 필요로 할 정보가 있는 페이지는 같은 URL에 확장자를 더하거나 바꾼 깨끗한 마크다운 버전을 제공한다: `page.html` → `page.html.md` 또는 `page.md`. 파일 이름이 없는 URL은 `index.html.md` 또는 `index.md`를 붙인다.
  - 찾기 쉽게 표준 링크 관계를 쓴다: `rel="alternate" type="text/markdown"`이 마크다운 버전을, `rel="describedby"`가 해당 llms.txt를 가리킨다. HTML `<link>` 요소나 HTTP `Link:` 응답 헤더로 제공할 수 있고, 헤더는 페이지를 고치지 않고 서버·CDN 설정만으로 추가할 수 있다. 예: `Link: </docs/page.html.md>; rel="alternate"; type="text/markdown", </docs/llms.txt>; rel="describedby"`.
- **URL 규칙 계산 예**: 
  | 원 URL | 마크다운 후보 |
  |---|---|
  | `/docs/page.html` | `/docs/page.html.md`, `/docs/page.md` |
  | `/docs/` | `/docs/index.html.md`, `/docs/index.md` |
  | `/guide`(확장자 없음) | `/guide.md` |
  | `/` | `/index.html.md`, `/index.md` |
- **llms.txt 안에서**: llms.txt의 링크는 가능하면 이 마크다운 버전을 가리켜야 한다. 에이전트는 llms.txt를 보고 필요한 링크만 따라간다.
- **현황(문서)**: nbdev 프로젝트는 모든 페이지의 `.md` 버전을 기본 생성한다. FastHTML 문서가 두 제안을 따른다. 주로 소프트웨어 문서에서 코딩 에이전트가 API 레퍼런스를 찾을 때 쓰인다.
- **주의(제안)**: 이는 제안(표준 아님)이므로 모든 에이전트가 따르는 것은 아니다. HTML과 마크다운 내용이 어긋나지 않도록 자동 생성하고 비공개 내용을 마크다운에 노출하지 않는다.

## 그림으로 보기
```mermaid
flowchart LR
  H["HTML 페이지<br/>/docs/page.html"] --> M["마크다운 버전<br/>/docs/page.html.md"]
  L["/docs/llms.txt"] --> M
  H -.->|"Link: rel=alternate"| M
```
```mermaid
flowchart TD
  A["에이전트"] --> L2["llms.txt 읽기"]
  L2 --> P["필요한 .md만 가져오기"]
  P --> C["토큰 절약"]
```

## 예시
- 사내 도움말 사이트에 `.md`를 자동 생성하는 빌드 단계를 추가하고, 서버에서 `Link: rel="alternate"; type="text/markdown"` 헤더를 붙이면 코딩 에이전트가 HTML 대신 마크다운을 읽는다.
- 교육 활용: 같은 문서의 HTML과 마크다운의 길이(토큰 수)를 비교하는 실습.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 마크다운 대체 페이지 | 페이지마다 같은 URL의 `.md` 버전 |
| [llms.txt](#llms-txt) | 사이트 안내 파일, 링크 목록 |
| robots.txt | 크롤러 접근 허용·금지 규칙 |

## 더 읽을거리
- [The /llms.txt file (llmstxt.org)](https://llmstxt.org/) — 제안 원문.
