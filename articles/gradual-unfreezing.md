# 점진적 해동

> 미세조정을 시작할 때 **마지막 층만 풀어 학습**하고, 그다음 한 층씩 앞쪽으로 풀어 가며 학습하는 방법(ULMFiT의 세 기법 중 하나). 한꺼번에 전부 풀어 기존 지식을 망치는 것을 막는다.

## 쉽게 말하면
얼어붙은 호수를 건널 때 가장자리부터 조금씩 시험하며 안으로 들어가는 것과 같다. 처음부터 한가운데로 뛰어들면 빠질 수 있다.

## 자세히
(ULMFiT arXiv 1801.06146 초록과 해당 페이지 요약, PyTorch 전이학습 튜토리얼 직접 확인 2026-12. 단계별 세부 절차는 초록에 없고 아래 순서는 일반적으로 알려진 방식이다.)
- **ULMFiT의 기법(페이지 요약)**: discriminative fine-tuning(층별 학습률), slanted triangular learning rates, **gradual unfreezing**. 보고된 성과: 텍스트 분류 6개 과제에서 대부분 오류를 약 18~24% 줄이고, 라벨 100개로 100배 많은 데이터로 처음부터 학습한 모델과 비슷한 수준.
- **일반적인 절차(이 지도의 정리)**: ① 모든 층 고정, 새 헤드만 학습 ② 마지막 층 그룹을 풀어 한 에폭 학습 ③ 그 앞 층 그룹을 추가로 풀어 학습 ④ 전부 풀릴 때까지 반복 ⑤ 층별 학습률([층별 학습률](#discriminative-learning-rate))과 함께 쓰면 앞쪽 층을 더 작게 학습.
- **PyTorch 튜토리얼과의 비교**: 튜토리얼은 두 극단 — 전체 미세조정 vs 마지막 층만 학습(고정 특징 추출기) — 을 보여 준다. 점진적 해동은 그 사이를 단계적으로 채운다([층 얼리기](#feature-extractor-freezing)).
- **이점**: 사전학습 지식 보존(파국적 망각 완화, [EWC](#elastic-weight-consolidation)와 목적이 비슷), 불안정한 초기 기울기가 앞쪽 층을 훼손하는 것을 방지.
- **비용**: 단계 수만큼 학습을 나눠 돌려야 해 설정이 복잡하다. 데이터가 충분하면 효과가 줄 수 있다.

## 그림으로 보기
```mermaid
flowchart LR
  S1["1단계: 헤드만"] --> S2["2단계: + 마지막 층"]
  S2 --> S3["3단계: + 그 앞 층"]
  S3 --> S4["전체 해동"]
```

## 예시
```python
for stage, layers in enumerate([[head], [head, layer4], [head, layer4, layer3]]):
    set_trainable(layers); train(epochs=1)
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 점진적 해동 | 층을 순서대로 풀며 학습 |
| 전체 미세조정 | 처음부터 전부 학습 |
| [층 얼리기](#feature-extractor-freezing) | 일부를 끝까지 고정 |
| 층별 학습률 | 모두 학습하되 학습률을 달리 |

## 더 읽을거리
- [ULMFiT (arXiv 1801.06146)](https://arxiv.org/abs/1801.06146) — 세 가지 미세조정 기법(초록 직접 읽음).
- [PyTorch: Transfer Learning Tutorial](https://docs.pytorch.org/tutorials/beginner/transfer_learning_tutorial.html) — 두 시나리오(직접 읽음).
