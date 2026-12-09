# 스트리밍 특징 push

> 실시간으로 계산된 특징 값을 배치 적재를 기다리지 않고 온라인·오프라인 저장소에 바로 써 넣는 방식. "최근 5분 클릭 수"처럼 신선도가 중요한 특징에 쓴다.

## 쉽게 말하면
매일 아침 창고에서 물건을 옮겨 오는 방식(배치 적재)은 점심 때 새로 들어온 물건을 못 판다. 새 물건이 입고되는 즉시 매장 선반에 올려 주는 직통 통로가 push다. 대신 같은 물건이 창고 장부에도 기록되도록 신경 써야 한다.

## 자세히
- **정의(Feast)**: PushSource는 특징 값을 온라인 또는 오프라인 저장소에 실시간으로 밀어 넣게 해 준다. 기존 `FeatureStore.write_to_online_store`를 대체한다(Feast 문서 2026-12 열람).
- **정의 방법**: `PushSource(name=..., batch_source=...)`를 만들고 feature view의 `source=`에 연결한다. push 스키마에는 엔티티 조인 키가 있어야 하고 하나의 push source가 여러 feature view를 먹일 수 있다.
- **호출**: `fs.push("push_source_name", dataframe, to=PushMode.X)`. `PushMode`는 `ONLINE`(기본), `OFFLINE`, `ONLINE_AND_OFFLINE`이다.
- **스트리밍 패턴**: Spark Structured Streaming의 `foreachBatch`에서 배치를 pandas로 바꿔 `store.push`를 부르는 방식이 흔하다. contrib의 스트림 프로세서도 있다.
- **batch_source를 둘지**: 과거 조회(학습용)나 오프라인→온라인 materialization이 필요하면 `batch_source`를 두고, 그 소스에도 데이터를 직접 적재해야 한다. 임베딩이나 학습 후 생성된 특징처럼 온라인 전용이면 생략한다.
- **계보**: `upstream_feature_view_names`로 외부 변환의 상위 의존성을 Feast UI 계보 그래프에 표시한다.
- **설계 포인트(일반 설명)**: ① 온라인만 쓰면 학습 시 같은 값을 재현할 수 없어 학습-서빙 불일치가 생기므로 오프라인에도 같은 값을 남긴다(`ONLINE_AND_OFFLINE`). ② 늦게 온 이벤트와 중복 push는 이벤트 시각 기준 덮어쓰기·멱등성으로 처리. ③ 실패 시 재시도와 신선도 모니터링.

## 그림으로 보기
```mermaid
flowchart LR
A["이벤트 스트림 Kafka"] --> B["Spark·Flink 집계"]
B --> C["store.push"]
C --> D["온라인 저장소 즉시 갱신"]
C --> E["오프라인 저장소 기록"]
D --> F["서빙 조회"]
E --> G["학습용 과거 조회"]
```

## 예시
```python
from feast.data_source import PushMode
fs.push("click_stats_push", df, to=PushMode.ONLINE_AND_OFFLINE)
```
스트림 작업이 1분 윈도우 클릭 수를 계산해 push하면 추천 모델이 몇 초 안에 최신 값을 읽는다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| push | 계산된 값을 저장소에 직접 씀(스트리밍) |
| [특징 materialization](#feature-materialization) | 배치 소스에서 끌어와 적재 |
| 온디맨드 변환 | 요청 시점에 계산, 저장 안 함 |
| [특징 레지스트리](#feature-registry) | 정의 목록, 값 저장 아님 |

## 더 읽을거리
- [Feast: Push source](https://docs.feast.dev/reference/data-sources/push) — PushSource 정의, PushMode, 스트리밍 사용, batch_source 유의점
