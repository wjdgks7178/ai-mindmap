# 토큰 카운팅의 제한

> 토큰 카운팅 엔드포인트는 요청을 보내기 전에 입력 토큰 수를 알려 주지만, **추정치이고 일부 입력(서버 도구, MCP 커넥터, URL·파일 소스)은 지원하지 않는다.** 한계를 알고 써야 비용·한도 계산이 어긋나지 않는다.

## 쉽게 말하면
택시를 타기 전에 앱이 알려 주는 "예상 요금"과 같다. 대체로 맞지만 실제 요금과 조금 다를 수 있고, 일부 특수한 코스(예: 고속도로 통행 구간)는 예상에 반영되지 않는다.

## 자세히
Anthropic 토큰 카운팅 문서(`/v1/messages/count_tokens`)를 직접 열어 확인했다(2026-12-15).
- **무엇을 세나**: Messages API와 같은 구조(시스템 프롬프트, 도구, 이미지, PDF)를 받아 `input_tokens`를 돌려준다. 예: `"You are a scientist"` + `"Hello, Claude"` → `{"input_tokens": 14}`.
- **추정치**: 실제 생성 시 입력 토큰이 약간 다를 수 있다. 시스템 최적화를 위해 자동으로 붙은 토큰이 셈에 포함될 수 있지만 **시스템이 추가한 토큰은 청구되지 않고** 내 콘텐츠만 청구된다.
- **오류가 나는 입력**(`invalid_request_error`): 
  - 서버 도구(웹 검색, 웹 가져오기, 코드 실행, 도구 검색 등. 단 advisor 도구는 예외).
  - MCP 커넥터.
  - `url` 또는 `file` 소스를 쓰는 `image`·`document` 블록 → **base64로 보내야** 센다.
  - 서버 도구나 MCP를 쓰는 요청의 실제 토큰은 Messages API 응답의 `usage`에서 확인한다.
- **도구**: 클라이언트 도구는 센다. advisor 도구는 실행기의 첫 샘플링 호출만 센다. 예: 날씨 도구 하나가 든 요청이 403토큰.
- **thinking**: 현재 어시스턴트 턴의 thinking은 입력 토큰에 포함되고, 이전 턴의 thinking 블록은 "모든 이전 턴을 유지하는 모델"에서만 포함된다(그 외 모델은 API가 제거해 세지 않음).
- **캐싱**: 토큰 카운팅은 캐싱 로직을 쓰지 않는다. `cache_control`을 넣어도 실제 캐싱은 메시지 생성에서만 일어난다.
- **이미지 검증**: `oversized_image: "error"`를 지정한 이미지 블록은 카운트 때도 Messages API처럼 거부된다.
- **비용·한도**: 카운팅은 **무료**지만 분당 요청 수 한도가 있다(Start 5,000 RPM, Build 10,000, Scale 20,000). 생성 요청 한도와 독립이다.
- 한계: 모델마다 토크나이저가 달라 다른 모델로 센 값을 재사용하면 안 된다([토크나이저 변경](#tokenizer-change-impact)).

## 그림으로 보기
```mermaid
flowchart LR
  R["요청 초안"] --> C["count_tokens 호출"]
  C --> N["input_tokens(추정)"]
  N --> D{"한도·비용 내?"}
  D -->|"예"| S["메시지 생성"]
  D -->|"아니오"| T["프롬프트 줄이기·모델 변경"]
```
```mermaid
flowchart TD
  I["입력 종류"] --> OK["시스템·메시지·클라이언트 도구·base64 이미지/PDF: 지원"]
  I --> NO["서버 도구·MCP·url/file 소스: 오류"]
  NO --> U["실제 usage로 확인"]
```

## 예시
```python
n = client.messages.count_tokens(model="claude-opus-5-5",
      system=sys_prompt, messages=msgs).input_tokens
if n > 150_000: ...   # 요약·분할 후 재시도
```
- 웹 검색 도구를 쓰는 에이전트는 사전 카운트가 불가하므로 응답의 `usage`를 누적해 예산을 관리한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| count_tokens | 보내기 전 입력 토큰 추정 |
| 응답 `usage` | 실제로 청구되는 토큰 |
| [작업 예산](#task-budgets) | 루프 전체 토큰을 조언하는 설정 |
| [토큰 기반 라우팅](#token-based-routing) | 센 값으로 모델을 고르는 활용 |

## 더 읽을거리
- [Token counting (Anthropic)](https://platform.claude.com/docs/en/build-with-claude/token-counting) — 지원 범위와 한도.
- [Count message tokens API 참조](https://platform.claude.com/docs/en/api/messages/count_tokens) — 필드 설명.
