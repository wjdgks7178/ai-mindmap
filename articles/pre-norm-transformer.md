# 사전 정규화 트랜스포머

> 트랜스포머 블록에서 층 정규화(LayerNorm)를 하위 층(어텐션·MLP) **앞**에 두는 구조(Pre-LN, x + Sublayer(LN(x))). 원래의 Post-LN보다 학습이 안정적이어서 오늘의 대형 모델이 주로 쓴다.

## 쉽게 말하면
공장 라인에서 검수 위치를 바꾼 것이다. 예전엔 "조립한 뒤 합친 물건을 검수"(Post)했는데, 새 방식은 "조립 전에 부품부터 검수"(Pre)한다. 검수 위치가 달라지면 불량이 줄고 라인을 처음 가동할 때(학습 초기) 충격이 작다.

## 자세히
- **Post-LN**(2017 원조): 출력 = LayerNorm(x + Sublayer(x)). 학습이 까다롭고 세심한 튜닝과 학습률 **워밍업**이 필요했다(위키피디아).
- **Pre-LN**: 출력 = x + Sublayer(LayerNorm(x)). 2018년에 여러 번 제안되었고 워밍업 없이 더 빨리 수렴한다고 서술된다. 잔차 경로가 순수 항등으로 남는다([잔차 연결](#residual-connection)).
- **근거 논문**: Xiong 외, "On Layer Normalization in the Transformer Architecture"(arXiv 2002.04745, 2020-02-12 제출, ICML 2020). 평균장 이론으로 Post-LN에서는 초기화 시 출력층 근처 기울기가 커 큰 학습률이 학습을 불안정하게 만들고 워밍업이 이를 완화한다고 보였다. Pre-LN은 초기화 시 기울기가 "well-behaved"하며, 워밍업 없이 학습해도 여러 과제에서 기준선과 비슷한 결과를 더 적은 학습 시간·튜닝으로 얻었다.
- **정규화 종류**: RMSNorm은 LayerNorm의 대안이며 Llama 계열이 쓴다고 위키피디아가 서술한다. GPT-2 이후 블록이 대체로 pre-normalization이라는 서술은 위키피디아 Residual neural network 항목에 있다.
- **주의**: Pre-LN이 항상 최종 성능이 더 높다는 뜻은 아니다. 이 글의 출처는 "안정성·워밍업 의존 감소"를 말한다(해석: 최종 품질은 별개 문제).

## 그림으로 보기
```mermaid
flowchart LR
    X["x"] --> LN["LayerNorm"] --> SUB["어텐션·MLP"] --> ADD(("+"))
    X --> ADD
    ADD --> Y["출력"]
```

```mermaid
flowchart LR
    X2["x"] --> S2["어텐션·MLP"] --> A2(("+"))
    X2 --> A2
    A2 --> LN2["LayerNorm"] --> Y2["출력"]
```

(위: Pre-LN, 아래: Post-LN)

## 예시
```python
x = x + attn(norm1(x))   # Pre-LN
x = x + mlp(norm2(x))
```
- 대형 언어 모델 학습에서 워밍업 설정을 줄이고 손실 스파이크를 줄이려 Pre-LN(또는 RMSNorm과 결합)을 고른다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| Pre-LN | 정규화가 하위 층 앞, 잔차 경로 순수 |
| Post-LN | 더한 뒤 정규화, 워밍업 필요 |
| LayerNorm 대 RMSNorm | 평균을 빼느냐 크기만 정규화하느냐 |
| [잔차 연결](#residual-connection) | 두 구조 모두의 뼈대 |

## 더 읽을거리
- [On Layer Normalization in the Transformer Architecture (arXiv 2002.04745)](https://arxiv.org/abs/2002.04745) — Pre-LN 대 Post-LN 분석.
- [Transformer (Wikipedia)](https://en.wikipedia.org/wiki/Transformer_(deep_learning)) — pre-LN, post-LN, RMSNorm 서술.
