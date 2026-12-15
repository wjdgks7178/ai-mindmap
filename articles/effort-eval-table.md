# effort 평가 표 만들기

> effort 평가 표는 같은 업무 사례 묶음을 effort 레벨(low·medium·high·xhigh·max)별로 돌려 **정확도·토큰·지연·비용**을 한 표에 나란히 적은 것이다. "어느 레벨부터 품질이 충분한가"를 내 데이터로 정하는 도구다.

## 쉽게 말하면
자동차 연비 시험처럼 속도(effort)를 바꿔 가며 같은 거리를 달려 "얼마나 빨리 도착했나(지연), 기름이 얼마나 들었나(토큰·비용), 안전하게 도착했나(정확도)"를 기록하는 표다. 공식 문서도 최고 설정이 항상 가성비가 좋지는 않다고 말한다.

## 자세히
Anthropic effort 문서(platform.claude.com/docs/en/build-with-claude/effort)를 직접 열어 확인했다(2026-12-15 기준).
- **레벨**: `low`, `medium`, `high`, `xhigh`, `max`. 대부분 모델의 기본은 `high`, Claude Opus 5.5와 Haiku 5.5는 `medium`. 모델별로 지원 레벨이 다르다(`xhigh`는 일부 모델만).
- **권고**: Claude Fable 5.2는 `high`로 시작하고, `xhigh`는 장시간 코딩·에이전트 작업에서 측정된 이득이 있을 때만, `max`는 한계 측정·시간과 토큰이 중요하지 않을 때만. 문서는 "max는 xhigh보다 느리고 비싼데 이득은 작은 경우가 많다"고 한다. 문서는 **자기 평가셋으로 effort 스윕을 돌리라**고 반복해서 권한다.
- **effort가 바꾸는 것**: 응답 텍스트, 도구 호출 인자, 생각(thinking)까지 **모든 출력 토큰**. 낮은 레벨은 도구 호출을 더 적고 짧게 한다.
- **표 양식**(이 지도의 제안):
  | 레벨 | 정확도(n=40) | 평균 출력 토큰 | thinking 토큰 | 평균 지연(초) | 성공 1건당 비용 | 실패 유형 |
  |---|---|---|---|---|---|---|
  | low | | | | | | |
  | medium | | | | | | |
  | high | | | | | | |
  | xhigh | | | | | | |
- **thinking 토큰 읽기**: 응답의 `usage.output_tokens_details.thinking_tokens`로 내부 추론 토큰을 볼 수 있다(청구되는 출력 토큰의 일부).
- **주의**: 레벨은 모델마다 보정이 달라서 같은 이름이 같은 양의 생각을 만들지 않는다. 사례 수가 적으면 차이가 잡음일 수 있다([평가 분산 보고](#eval-variance-reporting)).
- 한계: 표는 한 시점·한 모델 버전의 결과다. 모델이 바뀌면 다시 돌린다.

## 그림으로 보기
```mermaid
flowchart LR
  S["평가 사례 40건"] --> L1["low"]
  S --> L2["medium"]
  S --> L3["high"]
  S --> L4["xhigh"]
  L1 --> T["표: 정확도·토큰·지연·비용"]
  L2 --> T
  L3 --> T
  L4 --> T
  T --> D["가성비 좋은 최소 레벨 선택"]
```
```mermaid
flowchart TD
  A["effort 올림"] --> B["thinking·도구 호출 증가"]
  B --> C["정확도 ↑ 가능"]
  B --> D["토큰·지연·비용 ↑"]
  C --> E["포화 지점 찾기"]
```

## 예시
```python
for level in ["low", "medium", "high", "xhigh"]:
    r = client.messages.create(model=M, max_tokens=64000,
        output_config={"effort": level}, messages=msgs)
    th = r.usage.output_tokens_details.thinking_tokens
```
- 고객 문의 분류 40건을 레벨별로 돌려 보니 medium과 high의 정확도가 같다면 medium을 기본으로 하고 어려운 문의만 high로 올린다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| effort | 응답 전체에 쓰는 노력의 신호(소프트 가이드) |
| `max_tokens` | 요청당 출력 하드 상한 |
| [작업 예산](#task-budgets) | 에이전트 루프 전체에 거는 조언성 상한 |
| [effort 스윕](#effort-sweep) | 레벨을 바꿔 가며 시험하는 절차. 이 표는 그 결과 기록 |

## 더 읽을거리
- [Effort (Anthropic 문서)](https://platform.claude.com/docs/en/build-with-claude/effort) — 레벨·권고.
- [Steering thinking](https://platform.claude.com/docs/en/build-with-claude/thinking-steering-and-cost) — thinking 비용과 thinking_tokens.
