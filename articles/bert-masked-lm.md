# BERT와 마스크 언어모델 (MLM)

> BERT는 문장의 일부 단어를 [MASK]로 가리고 앞뒤 문맥을 모두 보며 원래 단어를 맞히는 방식(마스크 언어모델)으로 사전학습한 양방향 트랜스포머 인코더다(Google, 2018).

## 쉽게 말하면
국어 시험의 빈칸 채우기 문제를 수억 개 풀면서 언어를 익히는 모델이다. 빈칸의 앞뒤 문장을 모두 읽기 때문에 "배"가 과일인지 탈것인지 문맥으로 구분하는 감각이 길러진다.

## 자세히
(Devlin 외, arXiv 1810.04805 기준)
- **양방향 사전학습**: 왼쪽에서 오른쪽으로만 다음 단어를 예측하는 언어모델과 달리 좌우 문맥을 동시에 본다. 사전학습 후 **과제별 구조 변경을 거의 하지 않고** 출력 층 하나만 붙여 미세조정한다.
- **Task 1: MLM**: 각 시퀀스에서 WordPiece 토큰의 **15%**를 무작위로 선택해 예측한다. 선택된 토큰은 **80%는 [MASK]로, 10%는 무작위 토큰으로, 10%는 원래 토큰 그대로** 둔다. 미세조정 때는 [MASK]가 나타나지 않아서 생기는 사전학습-미세조정 불일치를 줄이려는 장치다. 가려진 위치의 출력 벡터 Tᵢ로 원래 토큰을 교차 엔트로피로 예측한다. 노이즈 제거 오토인코더와 달리 가려진 단어만 예측한다.
- **Task 2: NSP(다음 문장 예측)**: 문장 쌍 A,B에서 50%는 B가 실제 다음 문장(IsNext), 나머지는 무작위 문장. 질의응답·함의 판별처럼 두 문장의 관계가 필요한 과제를 위해 넣었다(후속 연구에서 NSP의 효과가 논쟁이 되었으나 이번에 확인하지 않음).
- **크기**: BERT-BASE(L=12, H=768, A=12, 1.1억 파라미터), BERT-LARGE(L=24, H=1024, A=16, 3.4억).
- **성능**(논문 주장): 11개 NLP 과제에서 당시 최고 성능. GLUE 80.5%(+7.7%p), MultiNLI 정확도 86.7%(+4.6%p), SQuAD v1.1 테스트 F1 93.2(+1.5), SQuAD v2.0 F1 83.1(+5.1).
- **쓰임**: 문장 분류, 개체명 인식, 질의응답. 문맥 임베딩([문맥 vs 정적 임베딩](#contextual-vs-static-embedding))의 대표 사례이며 토크나이저는 [WordPiece](#wordpiece-likelihood-merge)를 쓴다.

## 그림으로 보기
```mermaid
flowchart LR
    S["나는 [MASK]를 마셨다"] --> B["BERT 인코더: 좌우 문맥 모두 참조"]
    B --> P["[MASK] 위치 출력 → 어휘 소프트맥스"]
    P --> A["커피"]
```
```mermaid
flowchart TD
    T["선택된 15% 토큰"] --> M80["80%: [MASK]"]
    T --> M10["10%: 무작위 토큰"]
    T --> K10["10%: 그대로"]
```

## 예시
```python
from transformers import pipeline
fill = pipeline("fill-mask", model="bert-base-uncased")
print(fill("The capital of France is [MASK]."))
```
검색 서비스에서 BERT 계열 인코더를 미세조정해 질의-문서 관련도를 분류하는 식으로 쓴다. 생성 작업(글쓰기)에는 디코더형 모델이 더 흔하다(일반 지식).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| BERT(MLM) | 양방향 인코더, 빈칸 맞히기, 이해 과제에 강함 |
| GPT류(자기회귀) | 왼쪽에서 오른쪽으로 다음 단어 예측, 생성에 강함 |
| ELMo | LSTM 기반 문맥 임베딩 |
| [fastText](#fasttext-subword-vectors) | 문맥을 보지 않는 정적 서브워드 임베딩 |

## 더 읽을거리
- [BERT: Pre-training of Deep Bidirectional Transformers (arXiv 1810.04805)](https://arxiv.org/abs/1810.04805) — 원 논문.
- [The Illustrated BERT, ELMo, and co.](https://jalammar.github.io/illustrated-bert/) — 그림 설명.
