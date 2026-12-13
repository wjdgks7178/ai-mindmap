# 체크포인트 이력 정리

> LangGraph의 체크포인터는 **super-step마다 체크포인트를 저장**하므로 대화가 길어질수록 이력이 선형으로 쌓인다. 스레드 전체 삭제(`delete_thread`)는 동작하지만, **부분 정리(`prune`)는 내가 설치한 기본 저장소들에서 구현되어 있지 않았다.**

## 쉽게 말하면
게임 자동 저장이 한 턴마다 쌓이면 저장 파일이 점점 커진다. "이 저장 파일 전체를 지우기"는 쉽지만 "가장 최근 저장 하나만 남기고 정리하기"는 저장소 종류에 따라 지원 여부가 다르다.

## 자세히
(LangGraph 1.3.3과 `langgraph-checkpoint-sqlite`로 이 루틴이 직접 실행했다. 시간 여행의 갈래·리플레이 설명은 공식 문서 "Use time-travel"을 직접 읽은 내용을 따른다.)
- **이력이 쌓이는 속도(직접 실행)**: 5개 노드가 순차로 이어진 그래프를 같은 `thread_id`로 3번 호출하자 체크포인트 수가 **7 → 14 → 21**이 되었다(호출 한 번에 노드 5개 + 입력·시작 지점 2개). 노드 수에 비례해 호출마다 쌓인다.
- **스레드 삭제(직접 실행)**: `InMemorySaver.delete_thread("t")` 뒤 `get_state_history`는 **0개**였다. 스레드 전체를 지우는 방식은 동작했다.
- **부분 정리 API(직접 확인)**: 체크포인터에는 `prune(thread_ids, strategy=...)`가 있고 독스트링은 `"keep_latest"`(네임스페이스별 가장 최근 체크포인트만 유지)와 `"delete"`(전부 삭제) 전략을 설명한다. 그러나 **`InMemorySaver`와 `SqliteSaver`(설치된 버전)에서 `prune`을 호출하면 `NotImplementedError`** 가 났다. 이 환경에서는 부분 정리를 쓸 수 없었다. 다른 저장소(예: Postgres 등)가 구현하는지는 확인하지 못했다.
- **쓰는 법(일반 원칙)**
  1. **보존 정책을 먼저 정한다** — 시간 여행·감사에 필요한 기간(예: 30일) 이후의 이력은 요약만 남기고 삭제.
  2. 저장소가 `prune`을 지원하는지 **실행해서 확인**한다. 지원하지 않으면 스레드 단위 삭제나 저장소 자체의 정리 작업(예: DB 배치)을 쓴다. DB를 직접 지우는 방식은 버전별 내부 스키마에 의존하므로 위험하다.
  3. 정리 후에는 **그 이전 시점으로 리플레이·갈래가 불가능**해진다는 점을 운영 문서에 적는다.
  4. 개인정보 삭제 요청처럼 법적 삭제 요구가 있으면 스레드 삭제 경로를 갖춘다.
- **한계**: 위 결과는 설치한 버전 기준이며 이후 버전에서 구현될 수 있다. 용량 증가율은 상태 크기에 따라 달라지며 이 글에서는 바이트를 재지 않았다.

## 그림으로 보기
```mermaid
flowchart LR
  C1["호출 1: +7"] --> C2["호출 2: 누적 14"] --> C3["호출 3: 누적 21"]
```
```mermaid
flowchart TD
  P["정리 방법"] --> D["delete_thread: 스레드 전체 삭제(동작 확인)"]
  P --> K["prune keep_latest: 구현 안 된 저장소 있음(NotImplementedError)"]
```

## 예시
```python
cp = InMemorySaver()
cp.delete_thread("t")                      # 스레드 전체 삭제
cp.prune(["t"], strategy="keep_latest")    # 이 환경에서는 NotImplementedError
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 스레드 삭제 | 해당 스레드의 모든 체크포인트 제거 |
| prune keep_latest | 가장 최근 체크포인트만 남김(저장소에 따라 미구현) |
| 보존 정책 | 얼마나 오래 이력을 둘지 정하는 운영 규칙 |
| [체크포인트 보존](#langgraph-checkpoint-retention) | 같은 주제를 다룬 앞선 글 |

## 더 읽을거리
- [Use time-travel — LangGraph 문서](https://docs.langchain.com/oss/python/langgraph/use-time-travel) — 체크포인트로 리플레이·갈래(직접 읽음)
