# top-p와 top-k

> 둘 다 LLM이 다음 토큰을 뽑을 때 **확률이 낮은 후보를 잘라내는** 방법이다. top-k는 "상위 K개만", top-p는 "확률을 위에서부터 더해 p를 넘길 때까지만" 남긴다.

## 쉽게 말하면
식당 메뉴판에서 고른다고 하자. top-k는 "인기 메뉴 5개만 본다"이고, top-p는 "주문의 90%를 차지하는 메뉴까지만 본다"이다. 인기 메뉴가 한두 개로 압도적인 날엔 후보가 적게, 다 고만고만한 날엔 많이 남는다.

## 자세히
Hugging Face "How to generate" 글과 Nucleus Sampling 논문 초록(arXiv 1904.09751)을 확인했다.
- **top-k**: 가장 확률 높은 K개만 남기고 그 안에서 확률을 다시 나눠 뽑는다. GPT-2가 이 방식을 썼다. 약점은 K가 **고정**이라는 점 — 분포가 뾰족한 자리에선 나쁜 후보까지 남기고, 평평한 자리에선 괜찮은 후보를 잘라낸다.
- **top-p(nucleus)**: 누적 확률이 p를 넘는 가장 작은 집합만 남긴다. 글의 예에서 p=0.92일 때 한 단계는 9개, 다른 단계는 3개만 필요했다. 즉 후보 수가 **분포에 따라 변한다**.
- 논문 주장: 확률만 최대화하는 디코딩은 "밋밋하고 이상하게 반복적"인 글을 낳고, 꼬리를 잘라내는 nucleus sampling이 다양성을 유지하면서 사람 글에 더 가깝다.
- 블로그의 균형 잡힌 평가: 실무에서는 둘 다 잘 동작하고 top-p의 장점은 주로 개념적이다. 둘 다 반복 문장이 생길 수 있다는 연구(Welleck 외 2020)도 인용된다. 둘을 함께 쓸 수도 있다.
- **temperature**와 별개 축이다: 온도는 분포를 뾰족/평평하게 만들고, top-k·top-p는 그 뒤 후보를 자른다. 온도가 0에 가까우면 [탐욕 디코딩](#greedy-decoding)과 같아진다.

## 그림으로 보기
```mermaid
flowchart LR
  L["로짓"] --> T["temperature로 분포 조절"]
  T --> F["top-k 또는 top-p로 후보 자르기"]
  F --> S["남은 후보에서 확률대로 추첨"]
```
```mermaid
flowchart TD
  D1["뾰족한 분포"] --> K1["top-k=5: 나쁜 후보 포함"]
  D1 --> P1["top-p=0.9: 2~3개만"]
  D2["평평한 분포"] --> K2["top-k=5: 좋은 후보 손실"]
  D2 --> P2["top-p=0.9: 많이 유지"]
```

## 예시
- 사실 질의응답: temperature 낮게(또는 0), top-p는 기본값 그대로.
- 브레인스토밍: temperature를 올리고 top-p 0.9~0.95 정도로 꼬리만 잘라 냄(수치는 관행적 예시이며 모델·API마다 권장값이 다르다).
- API 문서에서 둘 다 제공하면 보통 하나만 조절하라고 안내하는 경우가 많으니 해당 문서를 확인한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| top-k | 후보 **개수** 고정 |
| top-p | 후보 **누적 확률** 기준, 개수 가변 |
| temperature | 분포의 뾰족함 조절, 후보를 자르진 않음 |
| [top-k 샘플링](#top-k-sampling) | top-k의 단독 설명 노드 |
| [top-p 샘플링](#top-p-sampling) | 상위 노드 |

## 더 읽을거리
- [How to generate text (Hugging Face)](https://huggingface.co/blog/how-to-generate) — top-k·top-p·temperature 비교.
- [The Curious Case of Neural Text Degeneration](https://arxiv.org/abs/1904.09751) — nucleus sampling 원 논문 초록.
