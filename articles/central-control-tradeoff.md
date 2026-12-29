# 중앙 통제의 장단점 (감독자 패턴)

> 감독자(supervisor) 패턴은 **한 노드가 모든 작업자 호출 순서를 정하는** 구조다. 흐름을 한 곳에서 보고 고칠 수 있어 **추적·통제가 쉽지만**, 모든 이동이 감독자를 거쳐 **단계 수와 지연이 늘고 감독자가 병목·단일 실패점**이 된다.

## 쉽게 말하면
회사에서 모든 업무 전달을 팀장 한 명이 받아 다시 나눠 주는 방식이다. 누가 무슨 일을 했는지 팀장이 다 알아서 관리가 쉽지만, 팀장이 바쁘면 모두가 기다리고 팀장이 잘못 지시하면 전체가 틀어진다. 담당자끼리 바로 넘기는 방식은 빠르지만 전체 상황을 누가 책임지는지 흐려진다.

## 자세히
(확인: 이 루틴에서 `langgraph` 1.3.6(Python 3.13)을 직접 설치해 감독자형과 동료 인계형 그래프를 만들어 실행. LLM 호출 없는 결정적 라우팅이므로 실제 LLM 감독자의 비용·지연은 별도다. 2026-12-29.)
- **직접 실행 1 (감독자형)**: 작업 3개(research → write → review)를 감독자가 하나씩 `Command(goto=작업자)`로 보내고 작업자는 항상 `goto="supervisor"`로 돌아오게 했다. 노드 실행 기록은 `SUP:route->research, W:research, SUP:route->write, W:write, SUP:route->review, W:review, SUP:done` — **총 7번**(감독자 4번 + 작업자 3번).
- **직접 실행 2 (동료 인계형)**: 작업자가 다음 작업자에게 직접 넘기게 하면 `W:research, W:write, W:review` — **총 3번**. 감독자형은 작업 수 n개에 대해 노드 실행이 약 2n+1번, 인계형은 n번이다. 감독자가 **LLM**이면 그 4번이 모두 LLM 호출이다(비용·지연 증가, 해석).
- **직접 실행 3 (잘못된 라우팅이 조용히 무시됨)**: 감독자가 존재하지 않는 작업자 `legal`로 `goto`하게 했더니 오류 없이 경고 `Task supervisor ... wrote to unknown channel branch:to:legal, ignoring it.`만 남기고 **그래프가 그대로 끝났다**(결과 `{'log': ['SUP:route->legal']}`). 라우팅 오류가 예외가 아니라 경고로만 나올 수 있으니 허용 목적지를 `Literal`·`destinations`로 선언하고 테스트로 막는다.
- **장점(해석)**: ① 모든 결정이 한 노드의 로그에 모여 디버깅이 쉽다. ② 우선순위·예산·종료 조건을 한 곳에서 강제한다. ③ 작업자 추가·교체가 쉽다(감독자 프롬프트·목록만 수정).
- **단점(해석)**: ① 단계 수·지연·비용 증가. ② 감독자의 컨텍스트가 길어져 판단이 흐려질 수 있음. ③ 감독자가 단일 실패점·병목. ④ 작업자 간 직접 협업이 필요한 일에는 어색함.
- **절충**: 간단한 순차 흐름은 정적 엣지로 직접 연결하고, 분기 판단이 필요한 지점에만 감독자(또는 조건부 엣지)를 둔다.

## 그림으로 보기
```mermaid
flowchart TD
  S["감독자"] --> R["research"]
  R --> S
  S --> W["write"]
  W --> S
  S --> V["review"]
  V --> S
  S --> E["END"]
```
```mermaid
flowchart LR
  A["research"] --> B["write"] --> C["review"] --> D["END"]
```

## 예시
```python
def supervisor(state) -> Command[Literal["research","write","review","__end__"]]:
    if not state["todo"]:
        return Command(goto=END)
    nxt = state["todo"][0]
    return Command(update={"todo": state["todo"][1:]}, goto=nxt)
```
작업 3개에서 노드 실행이 7번(감독자형) 대 3번(인계형)이었다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 감독자 패턴 | 중앙이 라우팅, 추적 쉬움·단계 많음 |
| 동료 인계(스웜 등) | 작업자끼리 직접 전달, 빠름·전체 파악 어려움 |
| 정적 엣지 | 고정 순서, 판단 필요 없을 때 가장 단순 |
| [감독자 패턴](#supervisor-pattern) | 상위 개념 |
| [Command: goto와 update](#command-goto-update) | 라우팅 도구 |

## 더 읽을거리
- [LangGraph 문서](https://langchain-ai.github.io/langgraph/) — 멀티에이전트 패턴(일부 페이지는 열지 못했고, 위 결과는 직접 실행으로 검증).
