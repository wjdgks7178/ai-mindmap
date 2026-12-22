# 보상 가중 손실

> 학습 샘플마다 **참여 정도(보상 r)**를 가중치로 곱해, 많이 시청한 클릭은 크게, 곧바로 이탈한 클릭은 작게(또는 0으로) 반영하는 손실. r이 모두 1이면 일반 교차 엔트로피와 같다.

## 쉽게 말하면
식당 후기를 반영할 때 "들어왔다가 바로 나간 손님"의 클릭과 "끝까지 먹고 간 손님"의 클릭을 똑같이 치지 않는 것이다. 끝까지 먹은 손님의 반응에 더 큰 목소리를 주고, 바로 나간 손님은 소리를 거의 없앤다.

## 자세히
(Yi 외, "Sampling-Bias-Corrected Neural Modeling for Large Corpus Item Recommendations", RecSys 2019를 정리한 노트 calwoo.github.io — 열어 읽음. 원논문 PDF는 직접 열지 못했으므로 2차 정리 기준)
- **정의**: 각 학습 쌍 (x_i, y_i)에 보상 r_i ∈ ℝ이 있다. 전체 소프트맥스 목적함수는 L_T(θ) = −(1/T) Σ r_i · log P(y_i | x_i; θ), 배치 버전은 L_B(θ) = −(1/B) Σ r_i · log P_B^c(y_i | x_i; θ) (P_B^c는 logQ 보정된 배치 소프트맥스 확률).
- **특수 경우**: 모든 r_i = 1이면 표준 교차 엔트로피.
- **논문 속 보상**: YouTube 학습 라벨에서 클릭을 양성 쌍으로 쓰고, 클릭 직후 이탈은 r = 0, 끝까지 시청은 r = 1로 둔다고 정리됨. 오프라인 YouTube 실험은 모든 클릭을 r = 1로 둔 단순화한 보상을 썼다.
- **주의**: r = 0이면 해당 항이 손실에서 완전히 사라진다(가중치를 낮추는 것이 아니라 제거). 노트는 시청 시간·비율을 r로 바꾸는 구체적 공식이나 정규화 방법은 제시하지 않는다고 한다.
- **활용 팁(일반 지식, 출처 미확인)**: r을 [0,1]로 정규화하거나 상한을 두어 극단적인 값이 손실을 지배하지 않게 한다. 배치 평균을 r의 합으로 나누는 정규화도 쓴다.
- **연결**: [logQ 보정](#logq-correction)은 어떤 항목이 음성으로 뽑히는지를, 보상 가중은 어떤 양성을 더 믿을지를 정한다. 둘은 독립적으로 결합된다.

## 그림으로 보기
```mermaid
flowchart LR
    C["클릭 로그"] --> R["보상 r 산정<br/>시청 비율 등"]
    R --> W["손실 항 × r"]
    P["배치 소프트맥스 P_B^c"] --> W
    W --> L["L_B = −Σ r·log P / B"]
```
```mermaid
flowchart TD
    A["즉시 이탈 r=0"] --> A1["손실 기여 없음"]
    B["부분 시청 r=0.4"] --> B1["약하게 반영"]
    C["완시청 r=1"] --> C1["표준 반영"]
```

## 예시
```python
# r: 시청 비율(0~1), logits: (B,B) logQ 보정된 점수
loss_i = F.cross_entropy(logits, torch.arange(B), reduction='none')
loss = (r * loss_i).sum() / B
```
교육 영상 추천이라면 "끝까지 시청 + 퀴즈 통과"에 r=1을, "30초 이내 이탈"에 r=0을 둘 수 있다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 보상 가중 | 샘플마다 중요도를 곱함 |
| 샘플 제외 | r=0이면 사실상 제외 |
| 가중 로지스틱 회귀 | 같은 아이디어를 이진 분류에 적용 |
| [WRMF 신뢰도](#wrmf-loss) | 암묵 피드백의 c_ui도 가중이지만 *MF 손실*에 적용 |

## 더 읽을거리
- [Sampling-Bias-Corrected Neural Modeling … 정리 노트](https://calwoo.github.io/notes/papers/sampling-bias-corrected-retrieval/) — 보상 r과 손실식.
- [Google Research 원논문 페이지](https://research.google/pubs/sampling-bias-corrected-neural-modeling-for-large-corpus-item-recommendations/) — 검색 결과로만 확인.
