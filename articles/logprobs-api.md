# logprobs 옵션

> 챗 API에서 `logprobs: true`를 켜면 모델이 출력한 각 토큰의 로그 확률과, 그 자리에서 후보였던 상위 토큰들의 로그 확률을 함께 돌려받는다.

## 쉽게 말하면
시험 답안지에 정답만이 아니라 "이 답을 얼마나 확신했는지"와 "2등 후보는 무엇이었는지"까지 적혀 나오는 것이다. 모델이 어디서 망설였는지 들여다보는 창문이다.

## 자세히
(OpenAI API 레퍼런스 Chat 문서를 읽고 정리. 확인 시점 2026-12-07)
- **`logprobs`** (불리언, 기본 false): true면 `message.content`의 각 출력 토큰에 로그 확률을 붙인다.
- **`top_logprobs`** (정수 0~20): 각 위치에서 가장 가능성 높은 대안 토큰을 몇 개 줄지. `logprobs: true`가 먼저 필요하고, 요청보다 적게 돌려줄 수 있다.
- **응답 구조**: `choices[i].logprobs.content[]`의 각 항목은 `token`, `logprob`, `bytes`(UTF-8 바이트, null 가능), `top_logprobs[]`를 가진다. 요청하지 않으면 `logprobs`는 null. 거절 응답용 `refusal` 배열도 있다.
- **특이값**: 상위 20개 밖의 아주 낮은 토큰은 `-9999.0`으로 표시된다.
- **읽는 법**: 로그 확률은 확률 p의 자연로그다. 직접 계산하면 -0.1→0.905, -0.69→0.50, -2.3→0.10, -4.6→0.01. 0에 가까울수록 확신이 크다.
- **활용(해석)**: 분류 답의 확신도 점수, 환각 의심 지점 찾기, 퍼플렉서티 계산, 객관식 후보 비교.
- **주의**: 모델·제공사에 따라 지원 여부와 상한이 다르다. 로그 확률은 "모델이 느끼는 확률"이지 실제 정답률(보정된 확률)이 아닐 수 있다.

## 그림으로 보기
```mermaid
sequenceDiagram
    participant U as 개발자
    participant A as API
    U->>A: logprobs=true, top_logprobs=5
    A-->>U: 토큰별 logprob와 상위 5개 후보
    U->>U: exp로 확률 변환 후 확신도 판단
```

```mermaid
flowchart TB
    R["choices[i].logprobs"] --> C["content[]"]
    C --> T["token / logprob / bytes"]
    C --> TL["top_logprobs[] 대안 후보"]
```

## 예시
```python
resp = client.chat.completions.create(
    model=MODEL, messages=msgs, logprobs=True, top_logprobs=5)
for t in resp.choices[0].logprobs.content:
    print(t.token, t.logprob)
```
"예/아니오" 분류에서 첫 토큰의 logprob를 확률로 바꿔 임계값을 걸 수 있다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [로그 확률](#log-probability) | 이 옵션이 돌려주는 값의 수학적 정체 |
| 신뢰도 보정 | logprob가 높아도 틀릴 수 있다. 보정은 별도 작업 |
| [퍼플렉서티](#perplexity) | logprob 평균에서 계산되는 지표 |

## 더 읽을거리
- [OpenAI API Reference: Chat](https://developers.openai.com/api/reference/resources/chat) — logprobs·top_logprobs 파라미터와 응답 구조
