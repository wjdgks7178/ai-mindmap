# LLM 파이프라인 이음매

> LLM 파이프라인에서 **한 부품의 출력이 다음 부품의 입력으로 넘어가는 경계**(프롬프트 조립 → 모델 호출 → 응답 파싱 → 도구 실행 → 저장). 가정이 깨졌을 때 가장 먼저 검사해야 하는 지점이다.

## 쉽게 말하면
배관에서 물이 새는 곳은 대부분 관 중간이 아니라 **관과 관을 잇는 이음매**다. 코드도 마찬가지로 부품 안보다 부품 사이에서 가정이 어긋난다. 이음매마다 압력 게이지를 달아 두면 어디서 샜는지 바로 안다.

## 자세히
(Anthropic Structured outputs 문서, 직접 읽음 + 설계 해석)
이음매 네 곳과 거기서 확인할 단언(assertion):
1. **프롬프트 조립**: 템플릿 변수가 모두 채워졌는가, 빈 문자열·`None`이 섞이지 않았는가, 토큰 수가 컨텍스트 한도 안인가.
2. **모델 호출**: `stop_reason`을 확인한다. 문서가 밝힌 예외 둘 — `refusal`이면 200이어도 출력이 스키마와 맞지 않을 수 있고, `max_tokens`면 JSON이 잘려 불완전할 수 있다(더 큰 `max_tokens`로 재시도).
3. **응답 파싱**: 구조화 출력(`output_config.format`)은 파싱 가능·필수 필드·타입을 보장하지만 **의미는 보장하지 않는다**. 문서가 알려 주는 구멍: 범위 제약(`minimum`, `maxLength` 등)은 API가 강제하지 않고, enum 문자열의 **대소문자가 달라질 수 있다**(대소문자 무시 비교 권장). 그래서 값의 범위·단위·날짜 형식은 코드로 한 번 더 단언한다.
4. **도구 실행·저장**: 도구 인자가 허용 범위인지(`strict: true`는 스키마 일치만 보장), 쓰기 전 멱등 키가 있는지, 외부 호출 결과가 기대 형태인지.
- **원칙**: 이음매에서 실패하면 조용히 넘기지 말고 즉시 멈춰 단계·값을 담아 보고한다 → [오류에 위치·이유 담기](#error-context-reporting). 단언은 "가정 한 줄"이어야 하며 모든 필드를 검사하려 들지 않는다.
- 구조화 출력은 인용(citations)과 함께 쓰면 400 오류, 프리필과도 호환되지 않는다는 점도 이음매 설계 시 알아 둘 제약이다(문서).

## 그림으로 보기
```mermaid
flowchart LR
    A["입력"] -->|"이음매1: 변수·토큰"| B["프롬프트 조립"]
    B -->|"이음매2: stop_reason"| C["모델 호출"]
    C -->|"이음매3: 스키마+값 범위"| D["파싱·검증"]
    D -->|"이음매4: 인자·멱등"| E["도구 실행·저장"]
```
```mermaid
flowchart TD
    R["응답 도착"] --> S{"stop_reason"}
    S -->|"refusal"| X["거절 처리"]
    S -->|"max_tokens"| Y["max_tokens 늘려 재시도"]
    S -->|"end_turn"| V{"값 범위 단언 통과?"}
    V -->|"예"| OK["다음 단계"]
    V -->|"아니오"| F["즉시 실패 + 위치 기록"]
```

## 예시
```python
resp = client.messages.create(...)
assert resp.stop_reason == "end_turn", f"seam2: {resp.stop_reason}"
data = json.loads(resp.content[0].text)
assert 0 <= data["score"] <= 100, f"seam3: score={data['score']}"
assert data["label"].lower() in {"low","mid","high"}, "seam3: enum"
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [경계에서 단언하기](#assertion-at-seams) | 기법. 이 글은 LLM 파이프라인의 구체적 지점 |
| [구조화 출력](#structured-outputs) | 형태 보장. 의미·범위는 이음매 단언이 맡음 |
| [빨리 실패하기](#fail-fast) | 상위 원칙 |
| [스키마 검증](#schema-validation) | 이음매3의 한 도구 |

## 더 읽을거리
- [Structured outputs (Anthropic)](https://platform.claude.com/docs/en/build-with-claude/structured-outputs) — 보장 범위, refusal·max_tokens·enum 대소문자 예외(직접 읽음).
