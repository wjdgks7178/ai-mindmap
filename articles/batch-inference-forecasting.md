# 배치 추론

> 시계열 예측에서 **배치 추론**은 수백~수만 개 시리즈를 하나씩 모델에 넣지 않고 묶음(batch)으로 한 번에 넣어, GPU를 꽉 채우고 시리즈당 비용을 낮추는 방식이다.

## 쉽게 말하면
택배 기사가 물건 하나마다 트럭을 출발시키면 기름값이 폭발한다. 같은 방향 짐 32개를 한 트럭에 싣고 한 번 다녀오면 한 개당 비용이 확 줄어든다. 단, 트럭이 너무 크면 짐이 다 찰 때까지 기다려야 해서 첫 번째 짐의 도착이 늦어진다(지연 vs 처리량).

## 자세히
(TimesFM GitHub README에서 확인한 내용. 아래 숫자는 해당 README의 주장이며 직접 재현하지는 않았다.)
- **입력 형태**: TimesFM 3.0 예시에서 `predict_batch`는 길이가 서로 다른 1차원 float32 배열 리스트(예: 길이 100, 72)를 받아 시리즈마다 점 예측 `forecast`와 분위수 9개(0.1~0.9)를 돌려준다. 묶음 크기는 `per_core_batch_size`(예시 32)로 정한다.
- **길이가 다른 시리즈**: 한 텐서로 묶으려면 길이를 맞춰야 한다. TimesFM MLX 백엔드 문서에는 `padding_mode`(`none`/`edge`) 옵션이 있고, 컨텍스트가 `global_context`(15,360)보다 길면 최근 지점만 남기고 자른다. PyTorch 백엔드의 패딩 방식은 해당 페이지에 적혀 있지 않았다.
- **묶음 크기의 효과(README 벤치마크, 330M 모델, Apple M4 Max, 컨텍스트 512·호라이즌 64)**:

| 배치 | p50 지연 | 처리량 |
|---|---|---|
| 1 | 11.1 ms | 90 시리즈/초 |
| 8 | 19.7 ms | 406 시리즈/초 |
| 32 | 48.1 ms | 666 시리즈/초 |

  묶음을 키우면 한 번 호출의 지연은 늘지만(11→48ms) 처리량은 약 7배 늘었다. 시리즈당 시간은 11.1ms → 1.5ms.
- **DataFrame 방식**: Chronos-3는 `predict_df`에 여러 시리즈가 든 DataFrame과 `id_column`을 주면 시리즈별로 한꺼번에 예측한다(내부 배치 처리는 README에 없음).
- **클라우드 배치**: TimesFM BigQuery 백엔드는 작은 묶음은 쿼리에 직접 넣고, 큰 묶음은 Parquet 임시 테이블로 올려 처리한다. 로컬 GPU가 없어도 대량 예측이 가능하다.
- **언제 쓰나(해석)**: 야간 일괄 예측(수요·재고)은 지연이 중요하지 않으니 배치를 크게, 대화형 대시보드는 작게 잡는다. GPU 메모리가 상한이므로 OOM이 나면 배치를 줄인다.

## 그림으로 보기
```mermaid
flowchart LR
    S["시리즈 N개<br/>길이 제각각"] --> P["길이 맞추기<br/>패딩·자르기"]
    P --> B["배치로 묶기<br/>예: 32개씩"]
    B --> M["모델 1회 호출"]
    M --> O["시리즈별 예측<br/>+ 분위수"]
```
```mermaid
flowchart TD
    A["배치 크기 ↑"] --> B["호출당 지연 ↑"]
    A --> C["시리즈당 비용 ↓<br/>처리량 ↑"]
    A --> D["GPU 메모리 ↑<br/>OOM 위험"]
```

## 예시
```python
# 길이가 다른 시리즈를 같은 길이로 맞춰 묶는 가장 단순한 예(왼쪽 0 패딩 + 마스크)
import numpy as np
series = [np.random.randn(n) for n in (100, 72, 128)]
L = max(map(len, series))
batch = np.stack([np.pad(s, (L-len(s), 0)) for s in series])        # (3, 128)
mask  = np.stack([np.r_[np.zeros(L-len(s)), np.ones(len(s))] for s in series])
print(batch.shape, mask.sum(1))   # 실제 값 개수: [100, 72, 128]
```
(실제 라이브러리는 마스크를 써서 패딩 구간을 무시한다.)

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 배치 추론 | 여러 시리즈를 한 번에 → 처리량↑ |
| 온라인(실시간) 추론 | 요청 하나씩, 지연 최소 |
| [처리량 vs 지연](#throughput-vs-latency) | 서빙에서 배치와 지연의 균형 |
| [추론 비용 비교](#inference-cost-comparison) | 정확도 대비 운영 비용 전체 그림 |

## 더 읽을거리
- [google-research/timesfm](https://github.com/google-research/timesfm) — `predict_batch`, 배치 벤치마크, BigQuery 백엔드(본문 확인).
- [amazon-science/chronos-forecasting](https://github.com/amazon-science/chronos-forecasting) — `predict_df`로 다중 시리즈 예측(본문 확인).
