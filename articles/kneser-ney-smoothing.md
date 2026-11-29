# Kneser-Ney 스무딩

> N-그램 언어 모델에서 학습 때 못 본 단어 조합에 0이 아닌 확률을 주는 보정법이다. 단어가 얼마나 자주 나왔는지가 아니라 "얼마나 다양한 앞 단어 뒤에 나왔는지"를 보는 것이 핵심이다.

## 쉽게 말하면
"Francisco"는 자주 나오지만 거의 항상 "San" 뒤에만 온다. "glasses"는 횟수가 비슷해도 reading, her, his 등 여러 단어 뒤에 온다. 낯선 문맥에서 다음 단어를 추측한다면 후자가 훨씬 그럴듯하다. 이 직관을 확률에 넣은 것이 Kneser-Ney다.

## 자세히
- **왜 보정하나**: 말뭉치에 없던 조합의 확률이 0이면 문서의 확률이 통째로 0이 된다. 스무딩은 자주 본 사건에서 확률 질량을 조금 덜어 못 본 사건에 준다(Jurafsky & Martin, Speech and Language Processing 3판 3장).
- **단순 방법의 한계**: Laplace(add-one)는 모든 카운트에 1을 더한다. 교재 예시에서 "want to"의 카운트가 0.66에서 0.26으로 크게 바뀌어 너무 많이 깎는다. 같은 장은 Laplace가 언어 모델링에 쓰기엔 성능이 모자란다고 적는다.
- **Kneser-Ney의 두 부품**(표준 정식화, 일반 지식으로 서술; 아래 장은 세부 공식을 싣지 않아 이 식은 교재에서 확인한 것이 아님):
  - 절대 할인: 본 조합의 카운트에서 고정값 d(보통 0.75)를 뺀다.
  - 연속 확률 `P_cont(w) = (w 앞에 온 서로 다른 단어 수) / (전체 서로 다른 이웃 쌍 수)`: 낮은 차수 확률에 원래 빈도 대신 이것을 쓴다.
- **직접 실행한 장난감 실험**(이 환경, 40단어 미만 말뭉치): "francisco" 4번·"glasses" 3번 등장, 그러나 앞 단어 종류는 1개 vs 3개. 연속 확률 0.038 vs 0.115. "reading" 뒤 확률은 P_KN(glasses)=0.337, P_KN(francisco)=0.029로 갈렸다. 단순 빈도(0.111 vs 0.083)로는 francisco가 앞선다.
- **위상**: Chen·Goodman(1999)이 보인 Modified Interpolated Kneser-Ney가 20세기 말~2000년대 N-그램 언어 모델의 표준 기준선이 되었고, SRILM·[KenLM](#kenlm)이 이를 구현한다. KenLM의 `lmplz`도 수정 Kneser-Ney를 쓴다.
- 신경망 LM이 등장한 뒤에도 데이터 필터링용 KenLM 모델은 Kneser-Ney 기반 그대로다.

## 그림으로 보기
```mermaid
flowchart TD
  C["관찰 카운트"] --> D["d만큼 할인"]
  D --> M["덜어낸 확률 질량"]
  M --> P["연속 확률로 분배<br/>앞 단어 종류 수 기준"]
  P --> F["최종 확률"]
```
```mermaid
flowchart LR
  A["Francisco<br/>앞 단어 1종"] -->|"낮은 연속 확률"| X["낯선 문맥에서 잘 안 나옴"]
  B["glasses<br/>앞 단어 3종"] -->|"높은 연속 확률"| Y["낯선 문맥에서도 그럴듯"]
```

## 예시
- KenLM으로 위키백과 모델을 만들면 새 문서 속 못 본 조합에도 확률이 매겨져 퍼플렉서티를 계산할 수 있다.
- 교육 활용: "AI는 못 본 말을 어떻게 추측하나"를 Francisco/glasses 예시 한 장으로 설명한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| Laplace(add-one) | 모든 조합에 1을 더함, 과하게 깎음 |
| Kneser-Ney | 앞 단어 다양성으로 낮은 차수 확률을 보정 |
| [N-그램 LM vs 신경망 LM](#ngram-lm-vs-neural-lm) | 스무딩이 필요한 방식 vs 임베딩으로 일반화 |

## 더 읽을거리
- [Speech and Language Processing 3장: N-gram Language Models](https://web.stanford.edu/~jurafsky/slp3/3.pdf) — 스무딩 개요, Chen·Goodman 역사(열어 확인).
- [KenLM (GitHub)](https://github.com/kpu/kenlm) — 수정 Kneser-Ney 구현.
