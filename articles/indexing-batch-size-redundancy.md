# 배치 크기와 중복 작업

> LangChain 인덱싱 API의 `incremental` 정리 모드에서, **같은 소스 문서의 조각(청크)이 여러 배치에 나뉘면** 같은 소스 ID에 대한 정리 작업이 배치마다 반복된다. 결과(최종 색인 상태)는 맞지만 효율이 떨어지므로 문서의 소스 ID 묶음이 한 배치에 들어가도록 **배치를 되도록 크게** 잡으라는 것이 공식 권고다.

## 쉽게 말하면
책 한 권을 15개 쪽지로 나눠 정리하는데, 5쪽지씩 3번에 나눠 처리하면 매번 "이 책의 옛 쪽지가 남아 있나?" 하고 서랍을 뒤진다. 15쪽지를 한 번에 처리하면 서랍을 한 번만 뒤지면 된다.

## 자세히
LangChain 소스 `langchain_core/indexing/api.py`의 경고문과 구현 흐름을 직접 읽고 정리했다.
- **경고문(요지)**: `incremental` 모드에서 특정 소스 ID의 문서가 서로 다른 배치에 걸쳐 나타나면 인덱싱 API가 **중복 작업**을 한다. 최종 인덱스 상태는 올바르지만 100% 효율적이지는 않다. 예: 한 문서가 15개 청크로 나뉘고 배치 크기가 5면 같은 소스 ID가 든 배치가 3개 생긴다. 중복을 줄이려면 **가능한 한 큰 배치 크기**를 고르라.
- **왜 중복이 생기나**: `incremental`은 각 배치를 색인한 뒤, 그 배치의 소스 ID들에 연결돼 있으면서 이번 색인 시작 시각 이전 기록(`before=index_start_dt`)인 키를 기록 관리자에서 `cleanup_batch_size`(기본 1,000)씩 조회해 지우는 과정을 **배치마다** 반복한다. 같은 소스 ID가 여러 배치에 있으면 같은 정리 조회가 그 횟수만큼 되풀이된다(소스 코드 흐름에서의 해석).
- **기본값**: `batch_size=100`, `cleanup_batch_size=1_000`.
- **선택지**
  1. 배치 크기를 키워 한 소스의 청크가 한 배치에 모이게 한다.
  2. 배치 크기를 정하기 어렵거나 로더가 전체를 한 번에 못 주면 **`scoped_full`**: 이번에 본 소스 ID를 메모리에 모아 두었다가 **끝에서 한 번** 정리한다. 소스 ID를 메모리에 보관하므로 1천만 건 이상 규모에서는 어차피 병렬화가 필요하다고 문서가 말한다.
  3. 문서는 `full` 모드를 쓰려면 로더가 전체 데이터를 반환해야 한다고 경고한다(일부만 반환하면 지우면 안 될 문서까지 삭제).
- **트레이드오프(제안)**: `incremental`은 색인 중에 계속 정리해 사용자가 중복 내용을 볼 가능성이 낮고, `scoped_full`·`full`은 색인이 끝난 뒤 정리하므로 그동안 옛 판과 새 판이 섞여 보일 수 있다. 배치가 클수록 메모리·한 번 실패했을 때 재시도 비용이 커진다.
- **확인법(제안)**: 반환되는 `num_added`, `num_updated`, `num_skipped`, `num_deleted`로 결과를 점검하고, 같은 소스를 두 번 돌렸을 때 `num_skipped`가 늘고 추가가 0인지 확인한다.

## 그림으로 보기
```mermaid
flowchart TD
  D["문서 1개 → 청크 15개 (소스 ID = A)"] --> B1["배치 1 (5개): A 정리"]
  D --> B2["배치 2 (5개): A 정리 반복"]
  D --> B3["배치 3 (5개): A 정리 반복"]
  B1 --> R["최종 상태는 정상, 작업은 중복"]
  B2 --> R
  B3 --> R
```
```mermaid
flowchart LR
  S["해결책"] --> S1["배치 크기 키움: 한 소스가 한 배치"]
  S --> S2["scoped_full: 끝에서 한 번 정리"]
```

## 예시
```python
from langchain.indexes import index
result = index(
    docs_source,                 # 청크 리스트(메타데이터에 source)
    record_manager, vector_store,
    cleanup="incremental",
    source_id_key="source",
    batch_size=1000,             # 한 소스의 청크가 한 배치에 모이도록 크게
)
print(result)  # {'num_added':…, 'num_updated':…, 'num_skipped':…, 'num_deleted':…}
```
- 교육 활용: 청크 15개, 배치 5 vs 15일 때 정리 조회가 몇 번 일어나는지 표로 세어 보게 한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| `batch_size` | 한 번에 색인하는 문서 수 |
| `cleanup_batch_size` | 삭제 대상을 한 번에 조회·삭제하는 수(기본 1,000) |
| `incremental` | 배치마다 소스 ID 단위 정리, 같은 소스가 나뉘면 중복 작업 |
| `scoped_full` | 이번에 본 소스 ID를 모았다 끝에서 정리 |
| [색인 정리 모드](#index-cleanup-modes) | 위 모드들의 상위 개요 |

## 더 읽을거리
- [LangChain `indexing/api.py` 소스](https://github.com/langchain-ai/langchain/blob/master/libs/core/langchain_core/indexing/api.py) — 경고문과 정리 루프(직접 읽음).
