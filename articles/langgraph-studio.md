# LangGraph Studio (LangSmith Studio)

> LangGraph로 만든 에이전트를 **그림으로 보며 실행·디버깅하는 전용 IDE**다. 지금 문서에서는 "LangSmith Studio"라 부르며, Agent Server API를 구현한 그래프라면 로컬이든 배포본이든 연결해 쓴다.

## 쉽게 말하면
자동차 정비소의 진단 모니터다. 코드만 읽으면 엔진 속이 안 보이지만, 모니터를 연결하면 어느 부품(노드)이 언제 돌았고 값(상태)이 어떻게 변했는지 화면에서 본다. 문제가 난 시점으로 되돌려 값을 바꿔 다시 돌려 볼 수도 있다.

## 자세히
(출처: LangChain 공식 문서 Studio·로컬 개발 가이드, 2026-12-03 확인. 이름·UI는 자주 바뀐다.)
- **기능**: 그래프 구조 시각화, 에이전트 실행과 대화, assistant·thread 관리, 데이터셋 대상 프롬프트 실험, 장기 기억 관리, **타임 트래블로 상태 디버깅**, LangSmith Cloud 원클릭 배포.
- **두 가지 모드**: Graph 모드는 거친 노드·중간 상태·LangSmith 연동까지 전부 보여 준다. Chat 모드는 채팅 에이전트용 간단 UI로, 상태가 `MessagesState`를 포함·확장해야 한다.
- **로컬 실행 순서(문서 기준)**
  1. `pip install langgraph-cli[inmem]`
  2. `langgraph.json`에 `dependencies`, `graphs`(이름 → `./파일.py:변수`), `env`를 적는다.
  3. `.env`에 LangSmith API 키와 모델 키를 둔다.
  4. `langgraph dev` → 포트 **2024**에서 서버가 뜨고 Studio 웹 UI 주소(`smith.langchain.com/studio/?baseUrl=http://127.0.0.1:2024`)가 출력된다.
- **핫 리로드**: 코드를 고치면 서버 재시작 없이 반영된다. CI 같은 곳에선 `--no-browser`.
- **배포 전 검증**: Docker 기반 `langgraph up`(포트 8123).
- 웹 UI는 LangSmith 계정·키가 필요하다(주의: 키·트레이스가 LangSmith로 전송될 수 있다 — 민감 데이터는 설정을 확인).

## 그림으로 보기
```mermaid
flowchart LR
  C["내 코드 + langgraph.json"] --> S["langgraph dev<br/>Agent Server :2024"]
  S <--> UI["Studio 웹 UI"]
  UI --> V["그래프 보기"]
  UI --> R["실행·중단점"]
  UI --> T["타임 트래블"]
```
```mermaid
sequenceDiagram
  participant 개발자
  participant Studio
  participant 서버 as Agent Server
  개발자->>Studio: 입력 전송
  Studio->>서버: run 시작
  서버-->>Studio: 노드별 상태 스트림
  개발자->>Studio: 과거 단계 선택·값 수정
  Studio->>서버: 해당 체크포인트에서 재실행
```

## 예시
- 고객 응대 에이전트가 엉뚱한 도구를 부를 때, 어느 노드에서 상태가 틀어졌는지 그림 위에서 짚고 그 시점부터 재실행.
- 터미널: `uv run langgraph dev --no-browser` 후 `curl`로 `/runs/stream`에 `{"assistant_id":"agent",...}`를 보내 API도 같은 서버로 시험.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| Studio | 개발·디버깅용 IDE(그래프 보기·재실행) |
| LangSmith 트레이싱 | 실행 기록을 사후에 관찰 |
| `langgraph dev` | 메모리 기반 로컬 서버(핫 리로드) |
| `langgraph up` | Docker 기반 운영과 비슷한 스택 |
| [what-if 디버깅](#what-if-debugging) | Studio의 타임 트래블 기능이 쓰는 기법 |

## 더 읽을거리
- [Studio 개요](https://docs.langchain.com/langsmith/studio) — 기능·모드·요구사항(열어서 확인).
- [로컬 개발 가이드](https://docs.langchain.com/langsmith/local-dev-testing) — `langgraph dev` 단계별 명령(열어서 확인).
