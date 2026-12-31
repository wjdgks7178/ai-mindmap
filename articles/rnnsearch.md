# RNNsearch

> Bahdanau·Cho·Bengio(2014)의 기계 번역 모델 이름. 번역하는 동안 원문의 관련 부분을 "소프트하게 찾아보는" 어텐션을 처음 넣은 인코더-디코더로 알려져 있다.

## 쉽게 말하면
기존 번역기는 원문 전체를 한 줄 메모(고정 길이 벡터)로 요약한 뒤 그 메모만 보고 번역했습니다. 긴 문장은 메모에 다 담기 어렵죠. RNNsearch는 단어를 옮길 때마다 원문으로 돌아가 "지금 옮길 부분은 어디였더라"를 확인하는 번역가입니다.

## 자세히
- **논문**: Neural Machine Translation by Jointly Learning to Align and Translate(arXiv 1409.0473, ICLR 2015 oral, 최초 제출 2014-09-01, v7 2016-05-19).
- **문제의식**: 기존 인코더-디코더가 원문을 **고정 길이 벡터**로 압축하는 것이 성능 향상의 병목이라고 봅니다.
- **해법(soft-search)**: 목표 단어를 예측할 때 원문에서 관련된 부분을 자동으로 찾습니다. 하드한 구간 분할을 따로 하지 않고, 정렬과 번역을 **하나의 신경망에서 함께 학습**합니다([소프트 정렬](#soft-alignment)).
- **성능**: 영어→프랑스어에서 당시 최첨단 구문 기반(phrase-based) 시스템과 비슷한 수준. 정성 분석에서 학습된 soft-alignment가 직관과 잘 맞았습니다.
- **이름과 실험**(논문 PDF 본문 확인): 논문이 제안 모델을 "RNNsearch"로 부르고, 비교 기준은 RNN Encoder–Decoder(RNNencdec, Cho 외 2014a)입니다. 각각 문장 길이 30단어까지(-30)와 50단어까지(-50)로 따로 학습했습니다. 평가는 WMT'14 test(news-test-2014, 3,003문장), 언어마다 가장 빈번한 3만 단어 shortlist를 사용했고, 은닉 유닛은 인코더·디코더 모두 1000개입니다.
- **인코더**: **양방향 RNN**(정방향·역방향 각 1000 유닛)으로, 각 단어의 annotation이 앞뒤 단어를 모두 요약하도록 두 방향 은닉 상태를 이어 붙입니다([양방향 RNN](#bidirectional-rnn)). 긴 문장에서 RNNencdec은 약 30단어를 넘으면 의미가 어긋나기 시작하지만 RNNsearch-50은 긴 문장도 올바르게 번역했다는 사례를 논문이 제시합니다.
- **영향**: 이후 [Luong 어텐션](#luong-attention)을 거쳐 트랜스포머의 자기 주의로 이어지는 출발점([Bahdanau 어텐션](#bahdanau-attention)).

## 그림으로 보기
```mermaid
flowchart LR
    X["원문 단어들"] --> E["양방향 인코더: 단어별 표현"]
    E --> A["정렬 점수 → 가중치(소프트)"]
    D["디코더 현재 상태"] --> A
    A --> C["문맥 벡터: 가중 평균"] --> Y["다음 목표 단어"]
```

```mermaid
flowchart LR
    O["기존: 원문 → 고정 길이 벡터 하나 → 번역"] --> N["RNNsearch: 단어마다 원문을 다시 참조"]
```

## 예시
- 영→불 번역에서 "European Economic Area"를 옮길 때 어순이 뒤바뀌는 부분도 어텐션이 올바른 원문 위치를 찾아 줌(논문 정렬 시각화 유형의 예).
- 교육: 어텐션의 출발 동기("긴 입력을 한 점에 압축하지 말자")를 알려 주는 핵심 논문.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| RNNsearch | 어텐션을 넣은 Bahdanau의 번역 모델 |
| RNNencdec | 고정 벡터만 쓰는 기본 인코더-디코더(비교 대상) |
| [Luong 어텐션](#luong-attention) | 어텐션 변형의 비교 연구(2015) |
| [트랜스포머](#transformer-architecture) | 순환 없이 어텐션만 쓰는 구조(2017) |

## 더 읽을거리
- [Neural Machine Translation by Jointly Learning to Align and Translate (arXiv 1409.0473)](https://arxiv.org/abs/1409.0473) — 초록: 병목·soft-search·성능.
