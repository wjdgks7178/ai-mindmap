# 샘플드 소프트맥스 손실

> 항목이 수백만 개인 카탈로그에서 소프트맥스 분모(전체 항목 합)를 다 계산하지 않고, **정답 1개 + 샘플링한 음성 n개**만으로 분모를 근사해 학습하는 손실.

## 쉽게 말하면
"백만 명 중 내 번호는 몇 번일까?"를 구하는 게임에서 매번 백만 명 전원과 비교하면 너무 오래 걸린다. 그래서 무작위로 몇백 명만 불러 놓고 "그중에서 내가 가장 높은 점수를 받게" 연습한다. 불려 나온 사람들이 인기 있는 사람 위주면 연습이 한쪽으로 쏠리므로 보정(logQ)이 필요하다.

## 자세히
(Khrylchenko 외, "Correcting the LogQ Correction: Revisiting Sampled Softmax for Large-Scale Retrieval", RecSys '25, arXiv 2507.09331 — PDF를 변환해 2~3절 읽음)
- **전체 소프트맥스**: 투 타워 모델 f_θ(u,d) = ⟨g_θ(u), h_θ(d)⟩일 때 P_θ(d|u) = e^{f(u,d)} / Σ_{d'∈D} e^{f(u,d')}. 손실은 −log P_θ(p|u). 카탈로그가 크면 분모 계산이 불가능하다.
- **샘플드 소프트맥스**: L_sampled(u,p) = −log [ e^{f(u,p)} / ( e^{f(u,p)} + Σ_{i=1}^n e^{f(u,d_i)} ) ]. d_i는 제안 분포 Q(d)에서 뽑은 음성.
- **편향**: 음성이 Q에서 나오므로 기댓값 분포가 모델 분포 P_θ에서 Q로 바뀌어 편향이 생긴다. Q가 P_θ와 크게 다를수록(예: 인기 편향된 배치 내 음성) 심하다.
- **보정**: Bengio & Senecal이 가중 중요도 샘플링으로 부분 보정을 제안했고, 그 결과가 표준 logQ 손실(logit에서 log Q(d) 빼기)이다([logQ 보정](#logq-correction)).
- **역사(논문 관련 연구 절)**: 신경 확률 언어모델의 대규모 어휘 소프트맥스 → 서브워드로 어휘가 줄며 NLP는 전체 소프트맥스가 가능해짐. 반면 검색·광고·추천(SAR)은 수백만 항목 카탈로그라 샘플드 소프트맥스가 여전히 필수. DSSM, YouTubeDNN이 샘플드 소프트맥스를 썼고, Yi 외가 logQ를 도입했으며 Google·Pinterest·ByteDance·Kuaishou가 표준으로 쓴다고 정리한다.
- **효과 근거**: 순차 추천에서 Wu 외는 샘플드 소프트맥스가 BCE·BPR보다 낫다고 보였고, BERT4Rec의 우위는 상당 부분 전체 소프트맥스를 쓴 덕분이었다는 후속 연구가 인용된다(Klenitskiy & Vasilev). Pinterest 산업 설정에서도 전체 소프트맥스가 SASRec을 크게 개선했다고 한다(논문 인용 기준).
- **논문의 주장**: 표준 logQ 유도는 양성도 같은 Q에서 샘플된 것처럼 가정하지만 양성은 결정적으로 삽입되므로 체계적 편향이 생기며, 양성을 분모에서 빼고 (1 − P(p|u))로 가중하는 수정안을 제안한다.

## 그림으로 보기
```mermaid
flowchart LR
    FULL["전체 소프트맥스<br/>분모 = 모든 항목"] -->|근사| S["샘플드 소프트맥스<br/>분모 = 정답 + n개 음성"]
    S --> Q["음성 ~ Q(d)"]
    Q --> B["분포 불일치 → 편향"]
    B --> C["logQ 보정"]
```
```mermaid
flowchart TD
    U["사용자 u"] --> F["점수 f(u,p)"]
    P["정답 p"] --> F
    N["음성 d1..dn"] --> G["점수 f(u,di)"]
    F --> L["−log e^f / (e^f + Σ e^g)"]
    G --> L
```

## 예시
```python
logits = torch.cat([pos_score[:,None], neg_scores], dim=1)   # (B, 1+n)
loss = F.cross_entropy(logits, torch.zeros(B, dtype=torch.long))  # 정답이 0번 열
```
카탈로그 500만 개에서 음성 1,000개만 쓰면 한 샘플당 점수 계산이 약 1/5,000로 줄어든다(단순 개수 비교).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 전체 소프트맥스 | 정확하나 분모에 전 항목 |
| 샘플드 소프트맥스 | 분모를 음성 n개로 근사, 편향 보정 필요 |
| BCE/BPR | 쌍별·이진 손실. 순위 지표와의 정합성은 소프트맥스가 좋다는 보고 |
| [배치 내 음성](#in-batch-negatives-sampling) | 샘플드 소프트맥스의 한 샘플링 방식 |

## 더 읽을거리
- [Correcting the LogQ Correction (arXiv 2507.09331)](https://arxiv.org/pdf/2507.09331) — 직접 읽은 핵심 출처.
