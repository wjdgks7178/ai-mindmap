# 혼합 네거티브 샘플링

> 투타워 학습에서 **배치 안의 다른 아이템(인배치)** 에 더해 **전체 아이템 코퍼스에서 균일 추출한 음성**을 섞어, 인기 아이템 쪽으로 쏠리는 선택 편향을 줄이는 방법(MNS, Google Play).

## 쉽게 말하면
시험 오답 보기를 같은 반 친구 답안(인기 있는 답)에서만 가져오면 보기들이 비슷비슷하다. 전교생 명단에서도 무작위로 몇 개 섞으면 다양한 오답이 생긴다.

## 자세히
(Yang 등, WWW'20 Companion 기준)
- **인배치 음성**: 같은 배치의 다른 사용자가 상호작용한 아이템을 음성으로 재활용(효율적). 하지만 **샘플링 분포 Q가 아이템 빈도(unigram) 분포가 되어** 인기 아이템이 음성으로 자주 뽑힌다.
- **MNS**: 인배치 음성 + **코퍼스에서 균일 샘플한 B′개** 음성을 함께 쓴다. 샘플링 분포는 unigram과 균일 분포의 **혼합**(배치 크기와 B′의 비율로 조절).
- **혼합 비율 주의**: 균일 비중이 너무 높으면 서빙 시 목표 분포에서 벗어나 성능이 나빠진다(논문 지적).
- **온라인 A/B(2주, 1% 사용자)**: 기존 sampled softmax 모델 대비 배치 음성만 쓴 투타워는 유의하게 나빴고, MNS는 **고품질 앱 설치가 +1.54%**(유의) 개선(논문 Table 3). 고품질 설치 = 설치 후 1일 안에 삭제하지 않고 실제 사용된 설치.
- 관련: [균등 vs 인기도 표집](#uniform-vs-popularity-sampling), [배치 내 음성](#in-batch-negatives).

## 그림으로 보기
```mermaid
flowchart LR
    B["인배치 음성 (인기 편향)"] --> M["혼합"]
    U["균일 코퍼스 음성"] --> M --> L["소프트맥스 손실"]
```
```mermaid
flowchart TD
    A["Q = unigram (배치만)"] --> B["인기 아이템 과다 음성"]
    C["Q = unigram + 균일 (MNS)"] --> D["편향 완화"]
```

## 예시
```python
neg_batch = item_emb[batch_ids]                 # 인배치
neg_unif  = item_emb[np.random.randint(0, N, size=B2)]   # 균일 추출
logits = u @ torch.cat([pos, neg_batch, neg_unif]).T
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 인배치 음성 | 효율적, 인기 편향 |
| 균일 음성 | 편향 적음, 쉬운 음성 위주 |
| MNS | 둘을 혼합 |

## 더 읽을거리
- [Mixed Negative Sampling for Learning Two-tower Neural Networks (WWW'20)](https://yangli-cs-ucsb.github.io/paper/www20_yang.pdf) — 방법과 A/B 결과.
