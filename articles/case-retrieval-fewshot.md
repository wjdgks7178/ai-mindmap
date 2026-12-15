# 사례 검색 few-shot

> 사례 검색 few-shot은 에이전트가 과거에 성공한 사례(에피소드)를 저장해 두었다가, **새 요청과 비슷한 사례를 검색해 프롬프트에 예시로 넣어** 그 추론 방식을 따라 하게 만드는 방법이다.

## 쉽게 말하면
숙련 상담원이 새 문의를 받으면 "예전에 비슷한 고객을 어떻게 풀었더라?" 하고 사례집을 펼쳐 본다. 사례집에는 상황, 판단 과정, 한 행동, 결과가 적혀 있다. 에이전트도 사례집을 검색해 같은 방식으로 일한다.

## 자세히
LangMem의 에피소드 기억 가이드(guides/extract_episodic_memories)를 직접 열어 확인했다.
- **Episode 스키마**: 문자열 필드 네 개 — `observation`(맥락과 상황), `thoughts`(결과로 이끈 내부 추론), `action`(무엇을 어떻게 했나), `result`(결과와 잘된 점·개선점 회고). 문서 설명은 "그 안의 에이전트 관점에서" 쓰도록 지시한다.
- **추출**: `create_memory_manager`에 `schemas=[Episode]`와, 성공한 설명과 전체 추론 사슬을 뽑으라는 지침을 준다. `enable_inserts=True`면 대화에서 뽑힌 에피소드를 돌려준다. 저장소와 연결된 `create_memory_store_manager`는 `("memories", "episodes")` 같은 네임스페이스를 쓴다.
- **검색과 사용**: 응답 전에 최신 사용자 메시지를 질의로 스토어를 검색(예제는 `limit=1`)하고, 일치하는 에피소드를 시스템 프롬프트의 "EPISODIC MEMORY" 항목에 observation·thought·action·result 순으로 넣는다. 응답 후 상호작용을 관리자에게 넘겨 저장한다 — 문서가 학습 루프라고 부른다. 문서는 이를 few-shot이라고 부르지는 않지만 과거 추론을 보여 줘 따라 하게 하므로 비슷하게 작동한다.
- **의미 기억과의 차이**: 의미 기억은 **사실**, 에피소드 기억은 **어떻게 해서 성공했는지**를 담는다.
- **실무 팁**(일반 권고): 유사도 검색 결과 수를 1~3개로 제한하고, 낡았거나 관련 없는 사례는 걸러 내며, 개인정보를 사례에 넣지 않는다.
- **한계**: 사례가 잘못되었거나 성공이 우연이었다면 잘못된 방식을 되풀이할 수 있다. 성공 여부 판정이 필요하다 — 문서 코드의 "성공했을 때만 저장" 주석은 예제에서 구현되지 않는다.

## 그림으로 보기
```mermaid
flowchart LR
  Q["새 요청"] --> S["유사 사례 검색"]
  S --> E["에피소드: 상황·생각·행동·결과"]
  E --> P["시스템 프롬프트에 삽입"]
  P --> A["에이전트 응답"]
  A --> M["상호작용을 저장 후보로"]
  M --> S
```
```mermaid
flowchart TD
  EP["Episode"] --> O["observation: 상황"]
  EP --> T["thoughts: 추론"]
  EP --> AC["action: 행동"]
  EP --> R["result: 결과·회고"]
```

## 예시
- IT 헬프데스크 봇: "VPN 연결 불가" 문의에 과거 성공 사례(관찰: 특정 OS, 생각: 인증서 만료 의심, 행동: 재발급 안내, 결과: 해결)를 찾아 같은 순서로 진단한다.
- 프롬프트 조각: `## EPISODIC MEMORY\nObservation: ...\nThought: ...\nAction: ...\nResult: ...`

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 에피소드 기억 | 성공한 상황·추론·행동·결과 |
| 의미 기억 | 사실·선호 |
| 절차 기억 | 에이전트 행동 규칙(시스템 프롬프트 개선) |
| [few-shot 프롬프팅](#few-shot-prompting) | 예시를 프롬프트에 직접 넣음. 사례 검색은 예시를 동적으로 고름 |

## 더 읽을거리
- [Extract episodic memories (LangMem)](https://langchain-ai.github.io/langmem/guides/extract_episodic_memories/) — 스키마와 코드.
- [LangMem 개념 가이드](https://langchain-ai.github.io/langmem/concepts/conceptual_guide/) — 기억 유형 비교.
