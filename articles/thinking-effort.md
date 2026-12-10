# thinking과 effort 조절

> Claude의 **생각(thinking)은 요청마다 모델이 필요 여부와 깊이를 스스로 정하는 적응형**이고, 그 빈도와 깊이를 조절하는 **1차 레버가 `effort`**(`output_config.effort`)다. 프롬프트 지시는 그다음 수단이다.

## 쉽게 말하면
직원에게 "알아서 필요하면 깊이 고민하라"고 맡겨 두고, 업무 성격에 따라 "오늘은 신속 모드/정밀 모드"라는 다이얼(effort)을 돌려 주는 것이다. 다이얼로 먼저 조절하고, 그래도 안 맞을 때만 메모(프롬프트)로 보충한다.

## 자세히
(Anthropic "Adaptive thinking" 문서 직접 확인, 2026-12-10. 모델별 동작은 문서 시점 기준이며 변동될 수 있다.)
- **적응형 생각**: 모델이 각 요청의 복잡도를 평가해 생각할지·얼마나 할지 정한다. 간단한 사실 질문은 생각 블록 없이 바로 답하고, 다단계 수학·까다로운 디버깅은 깊이 생각한다. 같은 대화 안에서도 생각 있는 턴과 없는 턴이 섞이므로 **"모든 응답이 생각 블록으로 시작한다"고 가정한 로직을 만들면 안 된다**.
- **effort 레벨별 생각 행동**: `max`(가장 쉽게, 길이 제약 없이 깊게) / `xhigh`(더 깊게, 장시간 탐색용) / `high`(대부분 모델 기본, 도움이 되는 요청에 생각) / `medium`(Opus 5.5·Haiku 5.5 기본, 간단한 질의는 생략 가능) / `low`(생각 최소화, 속도 우선). **어느 레벨도 매 요청에 생각 블록을 보장하지 않는다**. 도구 루프에서는 새 사용자 입력 뒤 첫 요청에 추론이 몰리고 도구 결과만 처리하는 후속 요청은 `xhigh`·`max`에서도 생각을 생략할 수 있다.
- **우선순위**: ① 워크로드의 품질·지연 균형에 맞는 effort를 정한다 ② 그래도 트리거링이 안 맞을 때만 프롬프트 지침을 더한다. **생각을 줄이려면 먼저 effort를 낮춘다.**
- **프롬프트 조절**: 시스템 프롬프트(전 요청에 적용)에 "생각은 지연을 늘리므로 다단계 추론에만 쓰라, 애매하면 바로 답하라"를 넣거나, 사용자 턴에 "Please think hard before responding."/"Answer directly without deliberating."를 붙여 **메시지별 조절**한다. 에이전트 하네스는 계획 단계에는 전자, 단순 확인에는 후자를 붙일 수 있다.
- **모델별 주의(문서)**: Sonnet 5.5는 시스템 프롬프트로 "생각을 줄여라"가 안정적이지 않고, Haiku 5.5와 Fable 5.2는 "생각하지 말고 바로 답하라"로도 생각이 멈추지 않았다(Anthropic 테스트). 이 경우 effort를 낮추거나 메시지별 effort(베타, 캐시 유지)를 쓴다.
- **검증**: 프롬프트 조절은 모델 행동을 바꾸는 변경이므로 대표 트래픽 샘플로 **생각 블록 비율·출력 토큰·지연**을 비교해 배포한다.

## 그림으로 보기
```mermaid
flowchart TD
  R["요청 도착"] --> J{"모델이 복잡도 판단<br/>effort가 가이드"}
  J -->|"간단"| D["바로 답변<br/>생각 블록 없음"]
  J -->|"복잡"| T["생각 후 답변"]
  E["effort 낮음"] -.-> D
  E2["effort 높음"] -.-> T
```
```mermaid
flowchart LR
  A["1단계: effort 설정"] --> B{"원하는 생각 빈도?"}
  B -->|"맞음"| C["완료"]
  B -->|"아니오"| P["2단계: 시스템·메시지 프롬프트 지침"]
  P --> V["3단계: 트래픽 샘플로 측정"]
```

## 예시
```python
resp = client.messages.create(
  model="claude-sonnet-5-5", max_tokens=4096,
  output_config={"effort": "low"},          # 생각 최소화
  messages=[{"role":"user","content":"이 문장 맞춤법만 고쳐줘"}])
```
고객 문의 분류는 `low`, 장애 원인 분석 에이전트의 계획 단계는 `high`로 설정해 비용과 품질을 맞춘다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| thinking | 모델의 내부 추론 단계(적응형) |
| [effort 파라미터](#effort-parameter) | 생각·텍스트·도구 호출 전반의 노력 수준 |
| [적응형 생각](#adaptive-thinking) | 필요 여부를 모델이 요청마다 결정 |
| [사고 연쇄 프롬프팅](#chain-of-thought-prompting) | 프롬프트로 단계별 풀이를 유도하는 기법 |

## 더 읽을거리
- [Adaptive thinking (Anthropic)](https://docs.anthropic.com/en/docs/build-with-claude/adaptive-thinking) — effort별 행동·프롬프트 조절, 직접 읽음.
- [Effort (Anthropic)](https://docs.anthropic.com/en/docs/build-with-claude/effort) — 레벨 정의·모델별 기본값, 직접 읽음.
