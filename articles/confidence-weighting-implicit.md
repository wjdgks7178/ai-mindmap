# 신뢰도 가중치 설계

> 암묵적 피드백(재생 횟수·클릭 수)을 "얼마나 확실한 선호인가"를 나타내는 **신뢰도 c**로 바꾸는 규칙. 원시 횟수를 그대로 쓰지 않고 변환하는 방식이 추천 품질을 좌우한다.

## 쉽게 말하면
한 곡을 1번 들은 것과 200번 들은 것은 "좋아한다"는 확신이 다르다. 그런데 200번이 1번의 200배 좋아한다는 뜻은 아니다. 횟수를 점수로 바꿀 때 "많이 들을수록 확신은 늘지만 점점 완만하게" 만드는 환산표가 신뢰도 설계다.

## 자세히
- **Hu 외의 기본형**(암묵적 피드백 ALS): 선호 p = 관측 여부(0/1), 신뢰도 c = 1 + α·r (r은 상호작용 횟수). 관측 안 된 칸은 p=0, c=1. 모든 칸에 걸쳐 합하므로 비관측이 약한 부정 신호가 된다.
- **`implicit` 라이브러리(Python, benfred)** 문서 기준:
  - `fit()`에는 사용자×항목 **희소 행렬**을 넣고, 0이 아닌 값이 신뢰도 값이다. 설정하지 않은 칸은 선호 0·신뢰도 1로 본다. 음수를 넣어 강한 비선호를 표시할 수도 있다.
  - ALS 주요 인자(CPU 버전): `factors` 기본 100, `regularization` 0.01, `alpha` 기본 1.0(긍정 예시에 주는 가중치), `iterations` 15, `use_cg`(켜짐, 켤레기울기 풀이로 가속).
  - **BM25 가중**: 항목 근접 모델용 함수 `bm25_weight`가 있으며 함수 기본값 K1=100, B=0.8. 공식 Last.fm 튜토리얼은 BM25 가중 뒤 ALS에 alpha=2.0을 사용한다. 정확한 내부 공식(1+α·r 인지 α·r 인지)은 직접 확인하지 못했다. 다른 구현에서 "관측 신뢰도에 1을 더하지 않는다"고 쓴 문서가 있어 구현마다 규약이 다르다.
- **설계 요령(해석)**: ① 횟수에 로그나 제곱근을 씌워 헤비 유저·인기 항목의 영향을 줄인다 ② 명시적 신호(구매·좋아요)는 암묵적 신호(조회)보다 큰 c ③ 부정 신호(건너뛰기·빠른 이탈)는 음의 값으로 ④ α·정규화·factors를 순위 지표(MAP·NDCG)로 튜닝한다. BM25는 빈번한 항목에 음수 가중을 줄 수 있어 ALS가 0 선호로 읽을 수 있다(.NET 포트 문서의 경고).

## 그림으로 보기
```mermaid
flowchart LR
    C["원시 횟수 r"] --> T["변환<br/>log·BM25·1+αr"]
    T --> M["사용자×항목 희소 행렬<br/>값 = 신뢰도"]
    M --> ALS["ALS 학습"]
```
```mermaid
flowchart TD
    E["구매·좋아요"] --> H["높은 c"]
    V["조회"] --> L["낮은 c"]
    S["건너뛰기"] --> N["음수 값"]
    H & L & N --> M["행렬"]
```

## 예시
```python
import implicit
from implicit.nearest_neighbours import bm25_weight

weighted = bm25_weight(plays_matrix, K1=100, B=0.8).tocsr()   # 사용자×항목
model = implicit.als.AlternatingLeastSquares(factors=64, regularization=0.01, alpha=2.0)
model.fit(weighted)
```
(공식 Last.fm 튜토리얼의 흐름을 따른 개념 예시. 현재 버전의 인자 위치는 공식 문서로 확인.)

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 선호 p | 좋아하는가(0/1) |
| 신뢰도 c | 그 판단을 얼마나 확신하는가 |
| [중력 정규화](#gravity-regularization) | 비관측 칸을 0쪽으로 끄는 항 |
| [제곱 손실의 한계](#squared-loss-limit) | ALS가 제곱 손실에서만 쉬운 이유 |

## 더 읽을거리
- [implicit — ALS API](https://benfred.github.io/implicit/api/models/cpu/als.html) — 인자와 신뢰도 정의.
- [benfred/implicit (GitHub)](https://github.com/benfred/implicit) — 알고리즘 목록, GPU 지원.
- [Tutorial: Last.fm 360K](https://benfred.github.io/implicit/tutorial_lastfm.html) — BM25 + ALS 흐름(검색 결과로 확인).
