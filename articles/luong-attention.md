# Luong 어텐션

> Luong·Pham·Manning(2015)이 제안한 기계 번역용 어텐션 변형. 모든 원문 단어를 보는 global 방식과 일부만 보는 local 방식을 비교했다.

## 쉽게 말하면
번역가가 문장을 옮길 때 원문 전체를 매번 훑을지(global), 지금 옮기는 부분 근처만 볼지(local) 고르는 문제입니다. Bahdanau가 "번역 중에 원문의 관련 부분을 돌아보자"는 아이디어를 냈다면, Luong은 "돌아보는 방식을 어떻게 설계하는 게 효과적인가"를 체계적으로 비교했습니다.

## 자세히
- **논문**: "Effective Approaches to Attention-based Neural Machine Translation"(arXiv:1508.04025, EMNLP 2015). 당시 어텐션은 NMT에 쓰였지만 어떤 구조가 유용한지 탐구한 연구는 적었다고 문제를 제기합니다.
- **두 방식**: **Global**은 모든 원문 단어를 항상 참조, **Local**은 한 번에 원문 단어의 일부(부분집합)만 참조합니다.
- **성능**(초록): WMT 영어↔독일어 번역에서 local 어텐션이 드롭아웃 등을 적용한 비-어텐션 시스템보다 BLEU가 5.0점 높았고, 서로 다른 어텐션 구조를 앙상블한 모델이 WMT'15 영→독에서 25.9 BLEU로 당시 최고 성능, 기존 최고(NMT+n-그램 재순위)보다 1.0 BLEU 높았습니다.
- **점수 함수**: 정렬 점수를 구하는 방식으로 dot·general·concat 세 가지를 비교한 것으로 알려져 있으나, 이번에 읽은 초록 페이지에는 없어 확인하지 못했다. 보통 [Bahdanau](#bahdanau-attention)의 덧셈형(additive)과 대비해 "곱셈형(multiplicative)" 어텐션이라 부른다.
- **계보**: 이후 트랜스포머의 scaled dot-product [자기 주의](#self-attention)로 이어지는 흐름의 중간 단계로 해석됩니다.

## 그림으로 보기
```mermaid
flowchart LR
    D["디코더 현재 상태"] --> G["Global: 원문 전체와 점수 계산"]
    D --> L["Local: 원문 일부 창만 점수 계산"]
    G --> C["문맥 벡터"]
    L --> C
    C --> O["다음 단어 예측"]
```

```mermaid
flowchart LR
    B["2014 Bahdanau: 덧셈형 정렬"] --> Lu["2015 Luong: global·local, 곱셈형"] --> T["2017 트랜스포머: 자기 주의"]
```

## 예시
- 영어→독일어 번역에서 동사가 문장 끝으로 가는 독일어 어순을 맞추기 위해 원문의 먼 위치를 참조.
- 교육: 어텐션이 "한 번에 얼마나 넓게 볼지"를 선택할 수 있다는 점을 보여 주는 사례(긴 문서에서 일부만 보는 효율화 아이디어와 연결).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [Bahdanau 어텐션](#bahdanau-attention) | 2014. 덧셈형 정렬 점수 |
| Luong 어텐션 | 2015. global/local 비교, 곱셈형 계열 |
| [자기 주의](#self-attention) | 같은 시퀀스 안의 위치끼리 주목. 트랜스포머의 핵심 |
| [소프트 정렬](#soft-alignment) | 정렬을 확률 가중치로 계산하는 발상(두 어텐션 공통) |

## 더 읽을거리
- [Effective Approaches to Attention-based NMT (arXiv 1508.04025)](https://arxiv.org/abs/1508.04025) — 초록(global·local, BLEU 결과)만 읽음.
