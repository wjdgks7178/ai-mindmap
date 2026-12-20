# implicit 라이브러리 ALS 실습

> 클릭·조회 같은 암묵적 피드백 데이터에 ALS 행렬 분해를 파이썬 몇 줄로 돌려 보는 실습. 핵심은 "횟수를 신뢰도 가중치로 넣는다"는 점이다.

## 쉽게 말하면
별점 대신 "몇 번 봤나" 기록만 있다고 하자. 한 번 본 것은 우연일 수 있지만 열 번 본 것은 확실히 좋아한다고 볼 수 있다. ALS는 본 횟수를 "얼마나 확신하는가"로 바꿔, 안 본 것도 약하게 "싫어할 수도"로 취급하며 취향 축을 학습한다.

## 자세히
(implicit 라이브러리 v0.7.2 문서, Hu·Koren·Volinsky 2008 기준)
- **라이브러리**: 클릭·조회 같은 암묵적 피드백용 빠른 협업 필터링 파이썬 패키지. 알고리즘: **ALS**(Hu 등 논문 + 켤레 기울기 변형), **BPR**, **LMF**(로지스틱 행렬 분해), 항목-항목 최근접 이웃(코사인·TF-IDF·BM25). Cython+OpenMP로 멀티스레드, ALS·BPR은 CUDA 커널 지원. ANN 라이브러리(Annoy, NMSLIB, Faiss)로 추천 생성을 가속할 수 있다.
- **이론(논문)**: 데이터를 "선호(p, 0 또는 1)"와 "그 선호에 대한 신뢰도(c)"로 해석한다. 검색에서 확인한 선형 형태는 c = 1 + α·r (r은 관측 횟수), 로그 형태도 제안됐다. 정확한 정의는 원문 확인 필요(원문 미확인).
- **입력**: 사용자×항목 희소 행렬에 **신뢰도 가중치**를 담는다. 문서는 가중치 계산법을 설명하지 않는다 → 직접 설계(횟수, 시청 시간 등).
- **ALS 학습**: 사용자·항목 요인을 번갈아 고정하며 최소제곱으로 푼다([SGD vs WALS](#sgd-vs-wals)).
- **주의(해석)**: 가중치 척도(α), 요인 수, 정규화가 성능을 좌우하므로 시간 분할 평가(최근 구간 홀드아웃)로 튜닝하고 [인기도 기준선](#popularity-baseline-recsys)과 비교한다.

## 그림으로 보기
```mermaid
flowchart LR
    L["클릭·구매 로그"] --> M["사용자×항목 희소 행렬: 신뢰도 가중치"]
    M --> F["ALS fit: 요인 64개"]
    F --> R["recommend(user)"]
    F --> S["similar_items(item)"]
```
```mermaid
flowchart TD
    A["사용자 요인 고정"] --> B["항목 요인 최소제곱"]
    B --> C["항목 요인 고정"]
    C --> D["사용자 요인 최소제곱"]
    D --> A
```

## 예시
```python
import implicit
model = implicit.als.AlternatingLeastSquares(factors=64)
model.fit(user_item_data)          # 희소 행렬: 행=사용자, 열=항목, 값=신뢰도
recs = model.recommend(userid, user_item_data[userid])
related = model.similar_items(itemid)
```
(공식 퀵스타트 형태.) 도서 대여 로그라면 값 = 1 + 5×대여 횟수 같은 식으로 구성하고, 마지막 달을 시험으로 남겨 두어 Hit Rate를 잰다(해석).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| ALS | 번갈아 최소제곱, 신뢰도 가중 |
| BPR | 쌍별 랭킹 손실로 학습 |
| LMF | 로지스틱 손실 |
| 항목-항목 이웃 | 학습 없이 유사도 |

## 더 읽을거리
- [implicit 공식 문서](https://benfred.github.io/implicit/) — 알고리즘 목록, 퀵스타트, GPU.
- [Hu et al. 2008 (강의 자료 사본)](https://samuel-deng.github.io/math4ml_su24/project/Hu_et_al.pdf) — 논문 원문 사본, 식 확인용(열어 보지 않음).
