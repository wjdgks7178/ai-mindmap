# 부분 호환의 함정

> "OpenAI 호환"이라는 서버도 **일부 기능만** 지원한다. 지원하지 않는 파라미터를 보내면 무시되거나 오류가 나고, 결과가 조용히 달라질 수 있다. 서버를 바꾸기 전에 **빠진 기능 목록**을 확인해야 한다.

## 쉽게 말하면
"USB-C 호환"이라는 충전기가 케이블은 맞아도 **고속 충전은 안 되는** 것과 같다. 꽂히니까 되는 줄 알았는데 일부 기능이 조용히 빠져 있다.

## 자세히
Ollama OpenAI 호환 문서(열어 확인)에서 확인한 **미지원 항목**:
- Chat Completions에서 **logprobs, `tool_choice`, `logit_bias`, `user`, `n`** 미지원(대부분 completions·embeddings에서도 해당 없음).
- Responses API는 **상태 없는(stateless) 방식만** 지원: `previous_response_id`·`conversation`·`truncation` 없음.
- 비전: base64 이미지만 지원하고 이미지 URL은 안 됨. `/v1/completions`의 `prompt`는 문자열만.
- 클라우드 쪽은 상태 있는 Responses, `/v1/responses`의 내장 웹 검색, 자유 형식 도구 호출 재생을 지원하지 않는다.
- **증상(일반 지식)**: 파라미터가 무시되어 출력이 예상과 다름(예: `tool_choice`로 도구 호출을 강제하려 했는데 모델이 안 부름), 계산해 둔 로짓·토큰 확률 기능이 없음, 후보 여러 개를 `n`으로 받으려다 1개만 옴.
- **확인 방법**: ① 서버 문서의 지원 표 ② 최소 호출 테스트(각 파라미터를 하나씩 켜서 응답 확인) ③ 응답 헤더·로그 확인 ④ 자기 서비스가 쓰는 기능 목록(도구 호출, JSON 모드, 스트리밍, 비전, 임베딩)을 표로 만들어 서버별로 ○/×.
- **우회**: `n`이 없으면 요청을 여러 번 보낸다(OpenAI Responses도 `n`이 없다는 공식 설명이 있음). 도구 호출 강제가 안 되면 프롬프트로 유도하고 결과를 검증한다.

## 그림으로 보기
```mermaid
flowchart LR
  R["내 요청: tool_choice, n=3, logprobs"] --> S["호환 서버"]
  S --> A["tool_choice: 무시됨"]
  S --> B["n=3: 1개만"]
  S --> C["logprobs: 오류 또는 없음"]
```
```mermaid
flowchart TD
  U["사용 기능 목록"] --> T["서버별 ○/× 표"]
  T --> V["최소 호출 테스트"]
  V --> D["교체 여부 결정"]
```

## 예시
- 사내 에이전트가 `tool_choice`로 특정 함수를 강제 호출하는 구조라면, Ollama로 바꿨을 때 강제가 안 된다. 호출 여부를 검증하는 코드를 두거나 프롬프트로 대체한다.
- 교체 전 체크리스트: 스트리밍 / JSON 모드 / 도구 호출 / 비전 / 임베딩 차원 / 상태 있는 대화.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 부분 호환 | 형식은 같으나 일부 기능 미지원 |
| [base_url 교체](#base-url-swap) | 교체 방법 |
| [Responses vs Chat Completions](#responses-vs-chat-completions) | 두 요청 형식의 차이 |
| 완전 호환 | 현실에서는 드묾 |

## 더 읽을거리
- [Ollama — OpenAI compatibility](https://docs.ollama.com/api/openai-compatibility) — 미지원 기능 목록(열어 확인)
