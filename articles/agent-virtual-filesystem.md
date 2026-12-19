# 에이전트 가상 파일시스템

> AI 에이전트에게 **파일 읽기·쓰기 도구**를 주고, 그 파일이 실제 디스크일 수도 LangGraph 상태나 저장소 속 가상 파일일 수도 있게 만든 구조다. 긴 도구 결과나 대화 기록을 프롬프트에 두지 않고 파일로 빼 두어 **컨텍스트를 아낀다.**

## 쉽게 말하면
책상이 좁은 작업자가 있다. 자료를 전부 책상(컨텍스트)에 올리면 금방 찬다. 옆 서랍(파일)에 넣어 두고 필요할 때 꺼내 보면 책상이 깨끗하다. 이 서랍이 진짜 서랍인지 임시 서랍인지는 "백엔드"가 정한다.

## 자세히
(2026-12-19, LangChain Deep Agents 공식 문서 "Backends"를 열어 읽고 정리, 프레임워크 버전에 따라 이름이 바뀔 수 있다)
- **도구**: Deep Agents는 `ls`, `read_file`, `write_file`, `edit_file`, `delete`, `glob`, `grep` 같은 파일 도구를 쓴다. 샌드박스나 `LocalShellBackend`를 쓰면 `execute`도 붙는다. 모든 도구는 교체 가능한 **백엔드** 위에서 돈다.
- **백엔드 종류**
  | 백엔드 | 저장 위치 | 특징 |
  |---|---|---|
  | StateBackend(기본) | LangGraph 상태 | **스레드 범위**. 한 대화 안의 턴 사이에는 남고 스레드끼리는 공유 안 됨. 서브에이전트와 공유 |
  | FilesystemBackend | 실제 디스크(`root_dir`) | 직접 디스크 접근. `virtual_mode=True`로 `..`·`~`·루트 밖 절대 경로를 막지 않으면 보안이 없다 |
  | StoreBackend | LangGraph 스토어 | 스레드를 넘어 유지. 네임스페이스로 사용자·어시스턴트·스레드별 격리(멀티 사용자면 반드시 설정) |
  | CompositeBackend | 경로 접두사로 분배 | 예: `/memories/`는 영속 저장, 나머지는 스레드 상태. 가장 긴 접두사가 이긴다 |
  | LocalShellBackend | 호스트 셸 | 격리 없음 |
- **컨텍스트 오프로딩**: 에이전트는 큰 도구 결과를 `/large_tool_results/`에, 대화 기록을 `/conversation_history/`에 기본 백엔드로 써서 프롬프트 밖으로 뺀다. 이진 데이터는 선택적으로 `/blobs/`에 둔다. 문서는 FilesystemBackend를 쓸 때 내부 파일이 프로젝트 파일과 섞이지 않게 CompositeBackend로 감싸라고 권한다.
- **경로가 곧 정책**: 경로가 라우팅 키이므로 `/workspace/`는 스레드 한정, `/memories/`는 장기 보존처럼 나눌 수 있다. `ls`·`glob`·`grep`은 여러 경로의 결과를 모아 원래 접두사를 유지한다.
- **주의**: 지속성은 백엔드마다 다르다(상태=스레드, 스토어·디스크=더 오래, 샌드박스=제공자 의존). 디스크 백엔드는 에이전트가 파일을 지울 수 있으므로 격리·권한을 먼저 확인한다 → [메모리 개인정보·보관](#memory-privacy-retention).

## 그림으로 보기
```mermaid
flowchart TD
    A["에이전트"] --> T["파일 도구<br/>read·write·grep"]
    T --> C["CompositeBackend"]
    C -->|"/memories/"| S["StoreBackend 영속"]
    C -->|"그 외"| St["StateBackend 스레드 한정"]
```
```mermaid
flowchart LR
    R["긴 도구 결과"] --> F["/large_tool_results/ 파일로 저장"]
    F --> P["프롬프트에는 경로와 요약만"]
    P --> M["필요할 때 read_file"]
```

## 예시
- 웹 검색 결과 5만 자를 프롬프트에 붙이지 않고 파일로 저장한 뒤 `grep`으로 필요한 문단만 읽는다.
- 교육 포인트: "컨텍스트는 책상, 파일은 서랍" 비유로 컨텍스트 비용 줄이기를 설명.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 가상 파일시스템 | 에이전트용 파일 도구 + 교체 가능한 저장소 |
| [Deep Agents](#deep-agents) | 이 구조를 포함한 에이전트 틀 |
| [AGENTS.md 장기 기억](#agents-md-memory) | 항상 로드되는 기억 파일(한 종류의 사용 예) |
| [체크포인터](#checkpointer) | 스레드 상태 저장(파일 도구와 다름) |

## 더 읽을거리
- [Deep Agents: Backends](https://docs.langchain.com/oss/python/deepagents/backends) — 백엔드 종류, 오프로딩 경로, 경로 라우팅.
