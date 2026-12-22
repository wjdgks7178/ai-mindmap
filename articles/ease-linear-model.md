# EASE 선형 모델

> Embarrassingly Shallow Autoencoder. 은닉층 없이 **아이템×아이템 가중치 행렬 B**(대각선=0)를 닫힌 해로 한 번에 구하는 선형 추천 모델로, 수 줄의 코드로도 최신 심층 모델과 경쟁했다(Steck, WWW 2019).

## 쉽게 말하면
"이 상품을 산 사람은 저 상품도 산다"는 연관표를 데이터 전체에서 한 번의 계산으로 만든다. 신경망처럼 오래 학습하지 않고 공식으로 바로 답을 얻는다.

## 자세히
(Steck, "Embarrassingly Shallow Autoencoders for Sparse Data", arXiv 1905.03375)
- **모델**: 사용자-아이템 이진 행렬 X를 B로 복원(X ≈ XB). 제약 **diag(B)=0**(자기 자신으로 자기를 복원하는 자명한 해 방지)과 L2 정규화 λ.
- **닫힌 해**: P = (XᵀX + λI)⁻¹ 를 구하고 **B̂ = I − P · diagMat(1 ⊘ diag(P))**. 논문 알고리즘은 numpy로 몇 줄: Gram 행렬 G=XᵀX의 대각에 λ를 더하고 역행렬 P를 구한 뒤 B = P / (−diag(P)), 대각을 0으로.
- **특징**: 아이템 수 |I|가 메모리에 들어가면 SLIM보다 학습 시간이 수 자릿수 짧다(논문). 논문은 EASE가 공개 데이터 대부분에서 심층 비선형 모델을 포함한 여러 최신 CF를 정확도에서 앞선다고 보고한다.
- **해석**: 이웃 기반 방식이 개념적으로 부정확한 아이템 유사도를 쓴다는 점을 지적하며 EASE가 원칙적인 이웃 모델이라고 본다.
- **한계(해석)**: 아이템이 수십만 개면 |I|² 메모리·역행렬 비용이 문제. 신규 아이템은 재계산 필요.
- **재현성 맥락**: 단순하지만 강한 기준선의 대표 사례([튜닝된 기준선 비교](#tuned-baseline-comparison)).

## 그림으로 보기
```mermaid
flowchart LR
    X["X (사용자×아이템)"] --> G["G = XᵀX + λI"] --> P["P = G⁻¹"] --> B["B = I − P·diag(1/diag P)"] --> S["점수 = X·B"]
```
```mermaid
flowchart TD
    A["제약 diag(B)=0"] --> B2["자기복원 방지"] --> C["다른 아이템에서 예측"]
```

## 예시
```python
G = X.T @ X; G[np.diag_indices_from(G)] += lam
P = np.linalg.inv(G)
B = P / (-np.diag(P)); np.fill_diagonal(B, 0)
scores = X_user @ B
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| EASE | 닫힌 해 선형 아이템-아이템 |
| [ItemKNN](#itemknn-baseline) | 유사도 이웃 평균 |
| SLIM | 반복 최적화(느림) |
| 오토인코더(깊은) | 은닉층, 반복 학습 |

## 더 읽을거리
- [Embarrassingly Shallow Autoencoders for Sparse Data (arXiv 1905.03375)](https://arxiv.org/abs/1905.03375) — 모델과 알고리즘 1.
