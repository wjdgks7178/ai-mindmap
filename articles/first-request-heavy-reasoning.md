# 첫 요청에 몰리는 추론

> 도구를 쓰는 에이전트 루프에서 **새 사용자 입력 직후의 첫 요청이 추론(thinking)의 대부분을 담당**하고, 도구 결과만 처리하는 후속 요청에서는 생각이 줄거나 생략되는 경향이다. 대화가 길어질수록 요청당 생각도 줄어드는 경향이 있다.

## 쉽게 말하면
요리 대회에서 심사위원은 레시피를 처음 받았을 때 길게 계획을 세우고, 그 뒤 재료가 하나씩 도착할 때는 계획대로 척척 진행한다. 첫 계획이 부실하면 뒤에서 아무리 빨리 움직여도 소용이 없다. 에이전트의 추론도 처음에 몰린다.

## 자세히
Anthropic의 「Steering thinking」과 「Thinking in tool and multi-turn workflows」를 직접 열어 확인했다(2026-12-15).
- **문서의 서술**: "도구 사용 루프에서 새 사용자 입력 뒤 첫 요청이 보통 추론의 대부분을 담당하고, 도구 결과만 처리하는 후속 요청은 `xhigh`·`max`에서도 생각을 건너뛸 수 있다. 요청당 생각은 대화가 길어질수록 줄어드는 경향이 있다. 어떤 레벨도 매 요청에 thinking 블록을 보장하지 않는다."
- **인터리브드 thinking**: 적응형 모드에서 자동으로 켜지며, Claude가 **도구 호출 사이**에 각 결과에 대해 생각할 수 있다. 문서의 예에서 인터리브드가 없으면 첫 응답에만 thinking이 있고 이후 응답엔 없으며, 있으면 계산기 결과를 받은 뒤·최종 답 전에도 thinking 블록이 나온다.
- **개발자가 지킬 것**: 도구 결과를 돌려줄 때 직전 어시스턴트 메시지(thinking 블록 포함)를 **수정 없이 그대로** 되돌려야 한다. thinking 블록을 버리면 오류가 없어도 그 안의 추론을 잃는다. 또 도구 루프는 하나의 어시스턴트 턴이므로 thinking 설정은 턴 사이에서만 바꾼다. 일부 최신 모델에서 도구 사용을 강제(forced tool use)하면 400 오류다.
- **설계상의 시사점**(이 지도의 해석): ① 에이전트의 계획·제약은 첫 요청 프롬프트에 충분히 담는다 ② 중간에 방향 수정이 필요한 어려운 단계는 "think carefully" 같은 메시지별 유도나 메시지별 effort를 고려 ③ 긴 루프에서 생각이 줄어 품질이 떨어지는지 로그로 확인.
- 한계: 이는 일반적 경향의 서술이며 모델·작업별 분포는 직접 측정해야 한다.

## 그림으로 보기
```mermaid
sequenceDiagram
  participant U as 사용자
  participant M as 모델
  participant T as 도구
  U->>M: 요청 (첫 요청)
  M->>M: 긴 thinking (계획)
  M->>T: 도구 호출 1
  T-->>M: 결과
  M->>T: 도구 호출 2 (thinking 짧거나 없음)
  T-->>M: 결과
  M-->>U: 최종 답
```
```mermaid
flowchart TD
  A["루프 진행"] --> B["첫 요청: 추론 집중"]
  A --> C["후속 요청: 결과 처리 · 생각 감소"]
  A --> D["대화 길어짐: 요청당 생각 감소"]
```

## 예시
- 코드 수정 에이전트에서 첫 요청에 "수정 전 테스트를 먼저 돌려 기준선을 확보하고, 수정 후 같은 테스트를 다시 돌린다"는 계획 지침을 넣는다.
- 로그에서 요청별 `thinking_tokens`를 찍어 첫 요청과 이후 요청의 분포를 비교한다(`usage.output_tokens_details.thinking_tokens`).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 첫 요청 집중 | 새 입력 직후 요청에 추론이 몰림 |
| 인터리브드 thinking | 도구 호출 사이에도 생각할 수 있는 기능 |
| [작업 예산](#task-budgets) | 루프 전체 토큰을 조언성으로 제한 |
| [생각량 유도](#thinking-steering-prompt) | 문구로 생각 빈도를 조절 |

## 더 읽을거리
- [Steering thinking (Anthropic)](https://platform.claude.com/docs/en/build-with-claude/thinking-steering-and-cost) — 첫 요청과 후속 요청의 thinking 경향.
- [Thinking in tool and multi-turn workflows](https://platform.claude.com/docs/en/build-with-claude/thinking-tool-workflows) — 인터리브드 thinking 흐름과 규칙.
