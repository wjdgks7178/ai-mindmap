# 새 세션 인계 요약

> 새 세션 인계(fresh-session handoff)는 **컨텍스트가 가득 찬 긴 작업을 끊고, 진행 파일·git 기록·기능 목록 같은 산출물을 남겨 새 컨텍스트의 에이전트가 이어받게 하는 방식**이다. 요약에만 맡기지 않고 "상태를 파일로" 남기는 것이 핵심이다.

## 쉽게 말하면
교대 근무마다 새 직원이 기억 없이 출근하는 공장이다. 업무 일지, 체크리스트, 변경 내역이 잘 정리돼 있으면 누가 와도 5분 만에 상황을 파악하고, 없으면 전임자가 뭘 하다 말았는지 추측하느라 시간을 쓴다.

## 자세히
(Anthropic Engineering "Effective harnesses for long-running agents"(2025-11-26) 직접 확인, 2026-12-10.)
- **문제**: 긴 작업은 여러 컨텍스트 창에 걸치고, 각 새 세션은 이전을 기억하지 못한다. 압축(compaction)만으로는 충분하지 않다. 하이레벨 프롬프트("claude.ai 클론을 만들어")만 주고 반복 실행하면 두 가지 실패가 나타났다. ① **한 번에 너무 많이 하려다** 컨텍스트가 끊겨 반쯤 구현된 기능이 문서화 없이 남음 ② 나중 세션이 진행된 모습을 보고 **"다 됐다"고 선언**.
- **해법(두 부분)**: ① **초기화 에이전트**(첫 세션 전용 프롬프트)가 `init.sh`, 활동 로그 `claude-progress.txt`, 첫 git 커밋, 그리고 요구 기능 전체 목록을 만든다 ② **코딩 에이전트**(이후 매 세션)는 **한 번에 기능 하나**씩 진척시키고 구조화된 갱신을 남긴다.
- **기능 목록**: 200개가 넘는 기능을 JSON으로 적고 모두 `passes: false`로 시작. 에이전트는 `passes`만 바꿀 수 있고 테스트를 지우거나 고치면 안 된다. 모델이 Markdown보다 **JSON을 덜 함부로 바꾼다**고 한다.
- **깨끗한 상태로 끝내기**: main에 합쳐도 될 정도(큰 버그 없음, 정돈, 문서화). 서술이 좋은 커밋 메시지와 진행 파일 요약을 남겨 git으로 나쁜 변경을 되돌린다.
- **시작할 때**: 진행 파일과 git 기록을 읽어 상태를 빠르게 파악한다("getting up to speed").
- **테스트**: 지시하지 않으면 기능이 끝까지 동작하는지 확인하지 않고 완료 표시한다. 브라우저 자동화로 사람처럼 검증하게 하면 크게 좋아졌다(알림창 같은 한계는 남음).
- 설계 요약: 요약문 하나에 기대지 말고 **파일(진행 로그, 기능 목록)과 git**을 인수인계 매체로 쓴다.

## 그림으로 보기
```mermaid
flowchart TD
  I["세션 1: 초기화 에이전트"] --> F["feature-list.json 모두 failing"]
  I --> P["claude-progress.txt"]
  I --> G["첫 git 커밋·init.sh"]
  F --> C1["세션 2: 기능 하나 구현"]
  P --> C1
  C1 --> U["테스트 후 passes 갱신<br/>커밋·진행 파일 업데이트"]
  U --> C2["세션 3: 파일과 git 읽고 이어감"]
```
```mermaid
sequenceDiagram
  participant N as 새 세션
  participant R as 저장소
  N->>R: 진행 파일과 git log 읽기
  N->>R: 실패 중인 기능 하나 선택
  N->>R: 구현·E2E 테스트
  N->>R: 커밋 + 진행 요약 기록
```

## 예시
- 이 지도의 루틴처럼: 시작할 때 AGENT.md와 changelog를 읽고, 노드마다 커밋·push하며 끝낸다. 한도로 끊겨도 다음 실행이 이어받는다.
- 인계 프롬프트 한 줄: "작업 전 `claude-progress.txt`와 `git log -10`을 읽고 `passes:false` 중 하나만 구현하라."

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 새 세션 인계 | 파일·git에 상태를 남기고 새 컨텍스트로 이어감 |
| [압축](#compaction) | 같은 세션 안에서 대화를 요약 |
| [구조화 노트](#structured-notes) | 인계에 쓰는 노트 파일 기법 |
| [컨텍스트 부패](#context-rot) | 긴 컨텍스트에서 성능이 떨어지는 현상, 인계의 동기 |

## 더 읽을거리
- [Effective harnesses for long-running agents (Anthropic)](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents) — 초기화·코딩 에이전트 구조, 직접 읽음.
- [Effective context engineering for AI agents (Anthropic)](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) — 압축·노트 비교, 직접 읽음.
