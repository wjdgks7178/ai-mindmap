# WSABIE 임베딩

> **이미지와 주석(라벨)을 같은 저차원 공간에 놓고**, 이미지 벡터와 라벨 벡터의 내적이 큰 라벨을 예측하도록 WARP 손실로 학습한 모델. Web Scale Annotation by Image Embedding의 약자.

## 쉽게 말하면
사진과 단어를 같은 지도 위의 점으로 찍는다. 고양이 사진 점은 "고양이" 단어 점 근처에 있게 학습한다. 새 사진이 오면 가장 가까운 단어를 읽어 낸다.

## 자세히
(Weston, Bengio, Usunier, IJCAI 2011 초록 기준)
- **문제**: 이미지 주석 데이터가 수천만 장·수만 개 라벨로 커졌다.
- **방법**: ① 이미지와 라벨을 **저차원 공동 임베딩 공간**에 학습 ② **상위 순위 정밀도**를 최적화하는 WARP 손실([precision@k 최적화](#precision-at-k-optimization), [샘플링 순위 어림](#rank-approximation-sampling)).
- **모델**: 이미지 특징 → 선형 사상 V → 공동 공간, 라벨 → 사상 W. 점수 f_y(x) = ΦW(y)ᵀΦI(x). 두 사상 행렬은 무작위 초기화, 노름 제약을 둔다.
- **결과(저자 보고)**: 여러 기준선을 이기고 더 빠르며 메모리를 적게 쓴다.
- **일반화**: 이후 임베딩 기반 추천·검색에서 같은 구조(입력과 후보를 같은 공간에, 순위 손실)가 널리 쓰인다(해석, 예: 투타워).

## 그림으로 보기
```mermaid
flowchart LR
    I["이미지 특징"] --> V["V (선형)"] --> E["공동 임베딩 공간"]
    L["라벨 id"] --> W["W (임베딩)"] --> E
    E --> S["내적 점수 → 상위 라벨 예측"]
```
```mermaid
flowchart TD
    T["WARP 손실로 학습"] --> A["정답 라벨이 상위에 오도록"]
```

## 예시
```python
score = img_emb @ label_emb.T         # (이미지, 라벨) 내적
top5 = np.argsort(-score, axis=1)[:, :5]
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| WSABIE | 공동 임베딩 + WARP |
| 일반 분류기 | 라벨 수만큼 출력층 |
| [투타워 추천](#ann-index-serving) | 비슷한 두 공간 구조(해석) |

## 더 읽을거리
- [WSABIE (IJCAI 2011)](https://static.googleusercontent.com/media/research.google.com/en//pubs/archive/37180.pdf) — 모델과 결과.
