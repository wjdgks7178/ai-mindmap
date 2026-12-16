# 중지 시퀀스 (stop sequence)

> 모델이 출력에서 **지정한 문자열을 만들면 즉시 생성을 멈추게** 하는 설정. 예: `"\n\n"`, `"###"`, `"</answer>"`.

## 쉽게 말하면
받아쓰기에서 "마침표 세 번이 나오면 거기서 펜을 놓으세요"라고 약속해 두는 것이다. 모델이 알아서 끝낼 때까지 기다리지 않고 약속한 신호에서 끊는다.

## 자세히
- MCP 샘플링 요청의 `stopSequences`: 생성을 멈추는 문자열 배열. 멈추면 결과의 `stopReason`이 `"stopSequence"`. 단, 클라이언트는 `stopSequences`를 **수정하거나 무시할 수 있다**(MAY) — 사용하는 모델이 지원하지 않을 수 있기 때문(MCP 사양, 2026-12-16 확인). 반면 [maxTokens](#max-tokens)는 반드시 지켜야 한다.
- 용도(일반 활용): 형식이 정해진 출력(구분자 앞에서 끊기), 대화형 프롬프트에서 모델이 다음 화자 역할까지 이어 쓰는 것 방지, 닫는 태그에서 종료.
- 주의: 중지 문자열 자체는 보통 출력에 포함되지 않는다(제공자별로 다를 수 있어 문서 확인).
- 구조화 출력에는 중지 시퀀스보다 JSON 스키마·도구 호출 같은 전용 기능이 더 안정적이다(일반 권고).

## 그림으로 보기
```mermaid
flowchart LR
  G["토큰 생성"] --> M{"출력에 stop 문자열?"}
  M -->|"아니오"| G
  M -->|"예"| S["즉시 중지<br/>stopReason stopSequence"]
```

## 예시
- 프롬프트: `질문: ...\n답:`  / stop: `["\n질문:"]` → 모델이 다음 질문을 지어내기 전에 끊는다.

## 헷갈리는 것과 비교
| 설정 | 멈추는 조건 |
|---|---|
| stop sequence | 특정 문자열 출현 |
| [max_tokens](#max-tokens) | 길이 한도 도달 |
| endTurn | 모델이 스스로 끝냄 |

## 더 읽을거리
- [MCP Sampling 사양](https://modelcontextprotocol.io/specification/latest/client/sampling) — stopSequences·stopReason 정의.
