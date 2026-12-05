# 교차 어텐션

> 질의(query)는 한 시퀀스에서, 키(key)와 값(value)은 다른 시퀀스에서 가져오는 어텐션. 인코더-디코더 구조에서 디코더가 인코더 출력을 참조할 때 쓴다.

## 쉽게 말하면
번역할 때 번역문을 쓰면서(질의) 원문 문장(키·값)을 계속 다시 훑어보는 것과 같다. 셀프 어텐션은 "자기 문장 안에서 서로 보기", 교차 어텐션은 "다른 문장을 보기"다.

## 자세히
(Wikipedia 「Attention (machine learning)」 기준)
- **교차 어텐션**: 질의는 한 시퀀스, 키와 값은 다른 시퀀스에서 온다. 인코더-디코더 설정에서 디코더가 인코더 출력에 주의한다.
- **셀프 어텐션**: 같은 메커니즘이지만 질의·키·값이 모두 같은 시퀀스에서 온다.
- **식(스케일드 닷-프로덕트)**: Attention(Q, K, V) = softmax(λQKᵀ)V, λ는 보통 1/d_K([softmax](#softmax)).
- **역사**: Bahdanau 등(2014)이 시퀀스-투-시퀀스 기계번역용 덧셈형 어텐션을 제안했고, 셀프 어텐션은 미분 가능 신경 컴퓨터·신경 튜링 머신 등에서 탐구된 뒤 2017년 트랜스포머 논문이 이들을 결합했다([Attention Is All You Need 2017](#attention-is-all-you-need-2017)).
- **T5 같은 인코더-디코더**: 모든 텍스트 과제를 텍스트-투-텍스트 형식으로 바꾸는 통합 틀(논문 초록)로, 번역·요약 같은 변환형 과제에 인코더-디코더 구조가 쓰인다([인코더 대 디코더](#encoder-vs-decoder)).
- 확산 모델에서 텍스트 조건을 받는 데도 교차 어텐션이 쓰인다고 [확산 모델 개요](#diffusion-models-overview)의 출처가 서술한다(Stable Diffusion의 U-Net).
- 한계: 이 어텐션 문서는 Stable Diffusion은 다루지 않는다.

## 그림으로 보기
```mermaid
flowchart LR
    E["인코더 출력<br/>키·값"] --> X["교차 어텐션"]
    D["디코더 상태<br/>질의"] --> X
    X --> O["다음 토큰 예측"]
```

```mermaid
flowchart TB
    S["셀프 어텐션<br/>Q K V 모두 같은 문장"]
    C["교차 어텐션<br/>Q는 문장 A, K V는 문장 B"]
```

## 예시
- 번역: 한국어 문장을 생성하면서 영어 원문의 어느 단어를 볼지 정해 정렬.
- 이미지 생성: 이미지 잠재 표현이 질의, 프롬프트 텍스트 임베딩이 키·값.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 교차 어텐션 | 서로 다른 두 시퀀스를 연결 |
| 셀프 어텐션 | 한 시퀀스 안의 토큰끼리 |
| [인과 마스킹](#causal-masking) | 미래 토큰을 가리는 방식(다른 축) |

## 더 읽을거리
- [Attention (machine learning) (Wikipedia)](https://en.wikipedia.org/wiki/Attention_(machine_learning)) — 교차·셀프 어텐션·식·역사.
- [Exploring the Limits of Transfer Learning with T5 (arXiv)](https://arxiv.org/abs/1910.10683) — 텍스트-투-텍스트 틀.
