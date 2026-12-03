# 실수 방지형 도구 설계 (Poka-yoke)

> 설명을 아무리 잘 써도 모델은 실수한다. 그래서 **인자 구조 자체를 바꿔 실수하기 어렵게** 만든다 — 제조업의 poka-yoke(포카요케, 실수 방지 장치)를 도구에 적용한 것이다.

## 쉽게 말하면
USB-C 단자는 거꾸로 꽂아도 들어간다. 옛 USB-A는 방향을 헷갈려 세 번 꽂게 만들었다. "주의해서 꽂으세요"라는 안내문(설명)보다 **거꾸로 꽂을 수 없는 모양**(설계)이 실수를 없앤다.

## 자세히
(출처: Anthropic "Building effective agents" 부록 2를 열어 확인, 2026-12-03.)
- **원칙 인용**: "Poka-yoke your tools. Change the arguments so that it is harder to make mistakes."
- **대표 사례**: SWE-bench 에이전트는 작업 디렉터리를 옮긴 뒤 **상대 경로**로 파일을 지정하다 실수했다. 도구가 **항상 절대 경로만 받도록** 바꾸자 모델이 "흠 없이" 썼다고 한다. 프롬프트 지시가 아니라 인자 규칙을 바꾼 것이다.
- **같은 부록의 관련 권고**: 모델이 글을 쓰다 막다른 곳에 갇히기 전에 **생각할 토큰을 충분히** 주기, 출력 형식은 인터넷 텍스트에 자연스럽게 나오는 형태에 가깝게(예: 줄 수 계산이 필요한 diff보다 전체 파일 쓰기가 쉬울 수 있음 — 글의 취지에 대한 요약, 원문 예시는 직접 확인할 것). 전체 프롬프트보다 **도구 최적화에 더 많은 시간**을 썼다는 보고.
- **적용 방법 예**
  - 자유 문자열 대신 **열거형(enum)**: `status: "open" | "closed"`.
  - 필수 인자를 명확히, 헷갈리는 인자 쌍은 하나로 합치기.
  - 되돌릴 수 없는 동작은 `dry_run=true` 기본값, 확인 토큰 요구.
  - 입력 검증 실패 시 **무엇이 틀렸고 어떻게 고치는지** 알려 주는 오류.
  - 경로·ID는 형식을 강제(절대경로, UUID 정규식).
- 주의: 지나치게 엄격하면 모델이 도구를 못 쓰는 상태에 빠질 수 있어, 오류 메시지로 교정 경로를 열어 둔다.

## 그림으로 보기
```mermaid
flowchart LR
  A["모델 호출: 상대경로 src/a.py"] --> X["도구가 거부<br/>절대경로 필요"]
  X --> B["모델: /repo/src/a.py"]
  B --> OK["성공"]
```
```mermaid
flowchart TD
  I["실수 방지"] --> D["설명으로 요청<br/>'절대경로를 써 주세요'"]
  I --> S["구조로 강제<br/>절대경로만 허용"]
  S --> R["더 확실"]
```

## 예시
```json
{"name":"delete_file",
 "input_schema":{"properties":{
   "path":{"type":"string","pattern":"^/"},
   "dry_run":{"type":"boolean","default":true}}}}
```
`path`는 `/`로 시작해야 하고, `dry_run`이 기본 true라서 실제 삭제는 모델이 명시적으로 false를 줘야만 일어난다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| Poka-yoke | 구조로 오용 차단 |
| [도구 설명 작성법](#tool-description-design) | 글로 올바른 사용 안내 |
| [입력 검증](#input-validation) | 서버 쪽에서 잘못된 입력 거부(보안·안정성) |
| [사람 승인 관문](#human-in-the-loop-gate) | 위험 동작 전 사람 확인 |
| [에이전트-컴퓨터 인터페이스](#agent-computer-interface) | 도구 설계 전반 |

## 더 읽을거리
- [Building effective agents](https://www.anthropic.com/research/building-effective-agents) — 부록 2의 poka-yoke·절대경로 사례(열어서 확인).
