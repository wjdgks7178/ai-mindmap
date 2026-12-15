# 반성으로 지침 개선

> 반성으로 지침 개선은 에이전트의 대화 기록과 그에 대한 피드백(점수·코멘트)을 모아 **무엇이 잘못됐는지 비평한 뒤 시스템 프롬프트를 고쳐 쓰는 루프**다. LangMem은 이를 절차 기억(procedural memory)이라 부른다.

## 쉽게 말하면
신입 상담원에게 매뉴얼을 주고, 매주 통화 녹취와 고객 평가를 보며 "이 부분이 부족했다"는 반성 메모를 쓴 다음 매뉴얼 문구를 고친다. 상담원(모델 가중치)은 그대로인데 매뉴얼(프롬프트)이 좋아지면서 행동이 달라진다.

## 자세히
LangMem 문서와 검색 요약으로 확인했다(2차 블로그는 보조).
- **함수**: `create_prompt_optimizer`는 대화와 그에 대한 피드백을 읽고 개선된 시스템 프롬프트를 돌려준다. 여러 프롬프트를 쓰는 에이전트는 `create_multi_prompt_optimizer`.
- **입력**: trajectories는 (대화, 피드백) 쌍의 목록이며 피드백은 점수와 코멘트다. 공식 가이드 예시는 화성 대화에 점수 0.5와 "위성 정보가 빠졌다"는 코멘트다. 호출은 `optimizer.invoke({"prompt": ..., "trajectories": ...})`.
- **`kind` 옵션**(현재 가이드·API 참조 기준, 기본값 gradient):
  - `gradient`: 두 LLM 호출로 나눈다 — 개선안을 제안하는 호출과 실제 프롬프트에 적용하는 호출. 반성 단계 수를 설정할 수 있다는 요약이 있다.
  - `prompt_memory`: 단일 단계. 간단한 메타프롬프트로 한 번에 갱신을 추론.
  - `metaprompt`: 반성과 추가 "생각" 시간으로 대화를 연구한 뒤 메타프롬프트로 갱신 제안.
- **버전 주의**: 오래된 블로그와 PyPI 구버전에 `strategy=` 인자가 보이지만 현재 문서는 `kind=`를 쓴다.
- **운영 시 고려**(이 지도의 정리):
  1. **피드백 품질**: 점수만 있고 이유가 없으면 개선 방향이 불분명하다.
  2. **과적합**: 몇 건의 불평에 맞춰 프롬프트를 고치면 다른 사례가 나빠진다 → 별도 평가셋으로 회귀 확인.
  3. **사람 검토**: 자동 수정된 지침을 배포 전에 읽는다.
  4. **버전 관리**: 지침 변경 이력을 남긴다([스킬 파일 버전 관리](#skill-file-versioning)).
- 한계: 프롬프트 최적화가 항상 성능을 올리는 것은 아니며 개선 폭은 작업마다 다르다.

## 그림으로 보기
```mermaid
flowchart LR
  C["대화 기록"] --> T["(대화, 피드백) 쌍"]
  F["점수·코멘트"] --> T
  T --> O["프롬프트 최적화기"]
  O --> N["개선된 시스템 프롬프트"]
  N --> A["에이전트 재배포"]
  A --> C
```
```mermaid
flowchart TD
  K["kind"] --> G["gradient: 비평 + 적용 2단계"]
  K --> P["prompt_memory: 1단계"]
  K --> M["metaprompt: 반성 + 메타프롬프트"]
```

## 예시
```python
optimizer = create_prompt_optimizer("anthropic:claude-sonnet-5-5", kind="gradient")
better = optimizer.invoke({"prompt": cur_prompt,
   "trajectories": [(conversation, "score=0.5; 위성 정보가 빠짐")]})
```
- 고객지원 봇: 한 주간 낮은 평가를 받은 대화 20건을 모아 지침을 수정하고, 고정 평가셋 40건으로 이전 버전과 비교한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 반성으로 지침 개선 | 프롬프트(절차 기억)를 고침 |
| 의미 기억 | 사실을 저장 |
| 파인튜닝 | 모델 가중치를 바꿈 |
| [실패 사례 기억](#failure-case-memory) | 실패 교훈을 사례로 저장 |

## 더 읽을거리
- [LangMem SDK launch (LangChain 블로그)](https://blog.langchain.com/langmem-sdk-launch/) — 절차 기억과 최적화기.
- [How to Optimize a Prompt (LangMem)](https://langchain-ai.github.io/langmem/guides/optimize_memory_prompt/) — 사용법.
- [Prompt Optimization API Reference](https://langchain-ai.github.io/langmem/reference/prompt_optimization/) — kind 옵션.
