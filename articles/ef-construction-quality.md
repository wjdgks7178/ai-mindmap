# ef_construction과 인덱스 품질

> HNSW에서 **`ef_construction`은 인덱스를 만들 때 쓰는 후보 목록 크기**다. 클수록 더 좋은 이웃 연결을 찾아 **인덱스 품질(검색 재현율)**이 오르지만 **구축 시간이 길어지고** 이득은 점점 줄어든다.

## 쉽게 말하면
새 이사 온 이웃을 동네 지도에 연결해 줄 때 후보를 많이 살펴볼수록 더 알맞은 이웃과 연결해 줄 수 있다. 그러나 후보를 많이 살필수록 지도를 만드는 데 시간이 오래 걸린다. 한 번 만들어 두면 계속 쓰므로 구축 때는 넉넉히 살피는 편이 이득인 경우가 많다.

## 자세히
(hnswlib 저장소의 `ALGO_PARAMS.md`를 2026-12-14에 읽었다.)
- **정의(문서)**: 질의 시 `ef`와 **같은 의미**이되 **인덱스 구축 때** 적용된다. 값이 클수록 인덱스 품질이 좋아지지만 구축 시간이 길어지고 **수익이 체감**한다.
- **점검법(문서)**: `ef = ef_construction`으로 **M개의 최근접 이웃**을 검색했을 때 재현율이 **0.9 이상**인지 확인하는 것이 빠른 점검 요령이다. 이 기준에 못 미치면 `ef_construction`이 낮다는 신호다.
- **다른 값과의 관계(문서)**: 재현율은 `M`, `ef_construction`, `ef`가 클수록 좋아진다. `M`을 바꾸면 `M × ef_construction`을 대략 일정하게 두라는 어림이 있다.
- **구축 파라미터는 고정, 질의 파라미터는 조절**: `ef_construction`은 구축 후 바꿀 수 없어 바꾸려면 **인덱스를 다시 만들어야** 한다. 반면 질의 시 `ef`는 언제든 바꾼다([ef_search 조절](#ef-search-tuning)).
- **튜닝 요령(제안)**
  1. 처음에는 `ef_construction`을 넉넉히(예: 100~200) 주고 구축한다.
  2. 질의 `ef`를 올려도 목표 재현율에 못 미치면 인덱스 자체의 품질 한계이므로 `ef_construction`과 `M`을 올려 다시 만든다.
  3. 구축 시간과 재구축 빈도(데이터 갱신 주기)를 고려해 균형을 잡는다.
- **한계**: 구체적인 숫자는 데이터 분포와 차원에 따라 다르므로 문서의 범위는 출발점일 뿐 측정으로 확인한다.

## 그림으로 보기
```mermaid
flowchart TD
  EC["ef_construction ↑"] --> Q["인덱스 품질 ↑ (재현율 ↑)"]
  EC --> T["구축 시간 ↑"]
  Q --> D["수익 체감"]
```
```mermaid
flowchart LR
  B["구축 때: M, ef_construction (고정)"] --> I["인덱스"] --> S["질의 때: ef (조절 가능)"]
```

## 예시
```python
p.init_index(max_elements=N, M=32, ef_construction=200)
# 점검: ef=ef_construction으로 M-최근접 재현율 ≥ 0.9 ?
```
- 교육 소재: "한 번 하는 준비 작업은 넉넉히, 매번 하는 작업은 가볍게"라는 비용 분배 원칙.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| `ef_construction` | 구축 시 후보 크기. 인덱스 품질 |
| `ef`(ef_search) | 질의 시 후보 크기. 재현율-속도 |
| [`M`](#hnsw-m-parameter) | 링크 수. 메모리 |
| 인덱스 재구축 | `ef_construction`·`M` 변경 시 필요 |

## 더 읽을거리
- [hnswlib ALGO_PARAMS](https://github.com/nmslib/hnswlib/blob/master/ALGO_PARAMS.md) — ef_construction 설명과 점검법(직접 읽음).
