# 높은 effort와 max_tokens

> effort를 `xhigh`·`max`처럼 높게 잡으면 모델이 생각하고 도구를 쓰는 데 토큰을 많이 쓴다. **`max_tokens`는 사고와 응답을 합친 총 출력의 하드 한도**라서, 너무 작게 두면 생각하다 한도에 닿아 응답이 잘린다. 그래서 높은 effort에서는 `max_tokens`를 크게 잡으라고 한다.

## 쉽게 말하면
시험 시간(max_tokens)이 정해져 있는데 어려운 문제를 오래 고민하면(높은 effort) 답안을 쓸 시간이 모자란다. 고민할 시간과 답안 쓸 시간을 합친 총 시간을 넉넉히 줘야 한다.

## 자세히
(2026-12-19, Claude 공식 문서 "Effort"를 열어 읽고 정리. 권장 수치는 문서 시점 기준이며 바뀔 수 있음)
- **하드 한도**: 문서는 `max_tokens`가 "사고 + 응답 텍스트"를 합친 **총 출력의 한계**라고 적는다. 사고 내용이 반환되지 않아도 한도에 포함된다(Sonnet 5.5 안내).
- **권장**: `xhigh`·`max`에서는 모델이 사고하고 서브에이전트·도구 호출을 오가며 일할 여유가 있도록 **큰 `max_tokens`**. Opus 5·4.8·4.7 문서는 **64k 토큰에서 시작해 조정**하는 것을 합리적 기본값으로 제시한다. Sonnet 5.5의 에이전트 코딩은 모델의 최대치인 **128,000**으로 두고 **스트리밍**하라고 안내한다.
- **`high` 이상도 주의**: Fable 5.2 문서는 `high` 이상에서 큰 `max_tokens`를 설정하라고 한다.
- **기본값이 다름**: 문서 기준 Opus 5.5·Haiku 5.5는 기본이 `medium`이고 나머지는 `high`. effort를 생략하면 모델마다 다른 단계로 돈다.
- **사고 설정과의 충돌**: 일부 모델은 `xhigh`·`max`에서 `thinking: {"type": "disabled"}`를 보내면 400 오류가 난다. 적응형 사고(기본)를 쓴다.
- **비용 관점**: 한도를 크게 잡는다고 항상 그만큼 쓰는 것은 아니다. effort와 과제 난이도가 실제 사용량을 정한다. 다만 `max`는 느리고 비싸며 이득이 작을 수 있다고 문서가 말한다.

## 그림으로 보기
```mermaid
flowchart LR
    T["사고 토큰"] --> S["합계"]
    R["응답 토큰"] --> S
    S --> C{"max_tokens 이내?"}
    C -->|"예"| OK["완전한 응답"]
    C -->|"아니오"| CUT["응답이 잘림"]
```
```mermaid
flowchart TD
    E["effort 높음 (xhigh/max)"] --> M["사고·도구 사용 증가"] --> K["max_tokens를 크게 (예: 64k부터)"]
```

## 예시
```python
resp = client.messages.create(
    model="...", max_tokens=64000,
    output_config={"effort": "xhigh"},
    messages=[{"role": "user", "content": "..."}],
)
```
(개념 예시. 모델명·값은 공식 문서에서 확인)
- 교육 포인트: "생각 예산과 답안 예산이 한 지갑에서 나온다"는 설명.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| max_tokens | 사고+응답 총량의 하드 한도 |
| effort | 사고·작업량 신호(예산 아님) |
| 컨텍스트 창 | 입력+출력이 담길 전체 한도 |
| [effort와 응답 길이](#effort-vs-response-length) | 길이는 프롬프트로 |

## 더 읽을거리
- [Claude Effort 문서](https://platform.claude.com/docs/en/build-with-claude/effort) — 모델별 `max_tokens` 권장과 사고 설정 충돌.
