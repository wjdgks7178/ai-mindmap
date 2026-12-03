# Matryoshka 절단

> **Matryoshka 임베딩**은 벡터의 **앞쪽 차원에 중요한 정보를 몰아 담도록 학습**해, 벡터를 앞에서부터 잘라(truncate) 짧게 써도 성능이 크게 떨어지지 않는다. 저장·검색 비용을 줄이는 데 쓴다.

## 쉽게 말하면
러시아 마트료시카 인형은 큰 인형 안에 작은 인형이 들어 있고, 작은 인형도 완성된 인형이다. Matryoshka 임베딩도 768차원 안에 256차원, 64차원짜리 "작은 완성본"이 들어 있다. 공간이 부족하면 작은 인형만 꺼내 쓰면 된다.

## 자세히
- **원리(논문 초록, arXiv 2205.13147, Kusupati 외, 2022-05-26 최초 제출·v4 2024-02-08)**: 하나의 임베딩이 여러 크기에서 모두 쓸 수 있도록 학습하는 **Matryoshka Representation Learning(MRL)**. 저자들은 ImageNet-1K 분류에서 같은 정확도로 **임베딩 크기를 최대 14배** 줄이고, ImageNet-1K·4K 대규모 검색에서 **최대 14배 실제 속도 향상**, 장꼬리 few-shot 분류에서 **최대 2% 정확도 향상**을 보고한다. 학습 파이프라인 변경이 거의 없고 추론·배포 비용이 추가되지 않으며, 비전(ViT, ResNet)·비전-언어(ALIGN)·언어(BERT)에서 보고했다. 코드는 RAIVNLab/MRL.
- **학습 방식(Hugging Face 블로그 직접 읽음)**: 학습 중 손실을 **여러 잘린 크기(예: 768·512·256·128·64)에서 각각 계산해 합산**한다. 그래서 앞쪽 차원이 가장 중요한 정보를 담게 된다.
- **자르는 법과 재정규화**: 처음 k개 값만 남긴다. 원래 벡터가 정규화돼 있었다면 자른 뒤에는 정규화가 깨지므로 **자른 뒤에 다시 정규화**해야 한다(블로그 저자 답변). Nomic v1.5는 수동으로 자를 때 `F.layer_norm`을 먼저 적용해야 한다고 블로그가 말한다.
- **수치(같은 블로그)**: STSBenchmark에서 **임베딩 크기 8.3%** 로 최대 성능의 **98.37%** 유지(일반 모델은 96.46%). 검색·저장 속도 향상은 "상당할 것"이라고만 적었고 **측정치는 없다**. 작은 임베딩을 만드는 시간은 전체 크기를 만드는 시간과 같다.
- **코드(Sentence Transformers)**: `SentenceTransformer("tomaarsen/mpnet-base-nli-matryoshka", truncate_dim=64)`로 불러오면 `encode`가 64차원 벡터를 준다.
- **한계(일반)**: Matryoshka로 **학습되지 않은** 모델의 벡터를 그냥 자르면 정보가 무작위로 사라져 품질이 크게 떨어질 수 있다. 어디까지 잘라도 되는지는 데이터마다 다르므로 [골든 쿼리](#golden-query-regression)로 차원별 품질을 확인한다.
- **교체 이야기와의 관계**: 모델을 바꿀 때 새 모델을 짧은 차원으로 쓰면 저장 비용이 줄어 전환 부담이 작아진다.

## 그림으로 보기
```mermaid
flowchart LR
  V["768차원 임베딩"] --> T1["앞 256개 사용"]
  V --> T2["앞 128개 사용"]
  V --> T3["앞 64개 사용"]
  T1 --> N["재정규화"]
  T2 --> N
  T3 --> N
  N --> S["저장·검색 비용 감소"]
```
```mermaid
flowchart TD
  L["학습 손실 합산"] --> D1["768에서 손실"]
  L --> D2["256에서 손실"]
  L --> D3["64에서 손실"]
  D3 --> R["앞 차원에 핵심 정보 집중"]
```

## 예시
```python
from sentence_transformers import SentenceTransformer
model = SentenceTransformer("tomaarsen/mpnet-base-nli-matryoshka", truncate_dim=64)
emb = model.encode(["The weather is so nice!", "It's so sunny outside!"])
print(emb.shape)   # (2, 64)
```
- 업무 장면: 문서 100만 건의 임베딩을 768차원에서 256차원으로 줄여 벡터 저장 용량을 약 3분의 1로 낮추되, 핵심 질의 세트의 recall이 허용 범위인지 확인한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| Matryoshka 절단 | 학습 단계에서 설계된 앞쪽 차원 절단 |
| PCA 차원 축소 | 학습 후 통계로 축소(별도 계산 필요) |
| 양자화 | 값의 정밀도를 낮춤(차원 수는 그대로) |
| [Drift-Adapter](#drift-adapter) | 모델 교체 시 질의를 옛 공간으로 변환 |

## 더 읽을거리
- [Matryoshka Representation Learning (arXiv 2205.13147)](https://arxiv.org/abs/2205.13147) — 원 논문 초록(직접 읽음).
- [Introduction to Matryoshka Embedding Models (Hugging Face)](https://huggingface.co/blog/matryoshka) — 절단·재정규화·코드(직접 읽음).
