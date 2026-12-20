# 고전 분류기 vs LLM 분류

> 텍스트 분류를 TF-IDF + 선형 모델 같은 고전 방식으로 할지, LLM에게 프롬프트로 시킬지의 선택. 속도·비용·라벨 데이터·설명 가능성에서 갈린다.

## 쉽게 말하면
고전 분류기는 업무를 몇 천 번 보여 주고 훈련한 전문 직원이다. 빠르고 싸지만 새 분류 기준이 생기면 다시 교육해야 한다. LLM은 설명서와 예시 몇 개만 보여 주면 바로 일하는 만능 인력이다. 유연하지만 건당 비용과 시간이 더 든다.

## 자세히
- **고전 방식**: [TF-IDF](#tfidf-vectorizer-settings) 특징 + 선형 모델·나이브 베이즈. scikit-learn 20 newsgroups 예제(메타데이터 제거 데이터, 학습 2034건·테스트 1353건, 4개 카테고리)의 정확도: Complement NB 0.779(학습 0.00127초), 로지스틱 회귀 0.771(0.108초), Ridge 0.760, Linear SVC 0.752, Random Forest 0.698. 문서는 Complement NB가 정확도와 속도의 균형이 가장 좋다고 정리한다. 이 숫자는 이 데이터·설정에서만의 결과다.
- **LLM 방식**: GPT-3 논문(arXiv 2005.14165)은 1,750억 파라미터 모델이 경사 갱신 없이 몇 개의 시연이나 지시만으로 번역·질의응답 같은 과제를 한다고 보고한다(분류 정확도 수치는 아님). OpenAI 프롬프트 가이드는 few-shot으로 예시를 프롬프트에 넣어 미세조정 없이 새 과제로 유도하고, 리뷰를 Positive/Negative/Neutral로 분류하는 예에서 "한 단어만 출력"을 지시하며 다양한 입력을 담은 예시를 권한다.
- **판단 기준**(해석): 라벨 데이터가 수천 건 있고 클래스가 고정되며 초당 처리량이 크면 고전 모델. 라벨이 없거나 기준이 자주 바뀌고 문맥·뉘앙스가 중요하면 LLM. 둘을 섞어(LLM으로 라벨링 → 고전 모델 학습) 쓰는 것도 흔한 방법이다.
- **평가는 같은 방식으로**: 어느 쪽이든 [메타데이터 누수](#metadata-leakage-text)가 없는 검증 세트로 클래스별 재현율을 비교한다.

## 그림으로 보기
```mermaid
flowchart TD
    Q["텍스트 분류가 필요"] --> L{"라벨 데이터 충분? 클래스 고정?"}
    L -->|"예, 대량 처리"| C["TF-IDF + 선형/NB"]
    L -->|"아니오 또는 기준 변동"| M["LLM few-shot 프롬프트"]
    M --> H["LLM으로 라벨링 후 고전 모델 학습도 가능"]
```
```mermaid
flowchart LR
    X1["고전: 빠름·저비용·재학습 필요"] --- X2["LLM: 유연·건당 비용·지연"]
```

## 예시
```
다음 리뷰를 Positive, Negative, Neutral 중 하나로 분류하세요.
출력은 단어 하나만. (예시 3개 포함)
리뷰: "배송은 빨랐는데 포장이 뜯겨 있었어요"
```
하루 100만 건 로그 분류는 고전 모델, 월 수백 건의 새 유형 고객 의견 분류는 LLM이 적합하다(일반적 선택 기준).

## 헷갈리는 것과 비교
| 구분 | 고전 | LLM |
|---|---|---|
| 필요 데이터 | 라벨 수천 건 | 지시+예시 몇 개 |
| 속도·비용 | 매우 빠름·저렴 | 느리고 건당 비용 |
| 기준 변경 | 재학습 | 프롬프트 수정 |
| [Complement NB](#complement-naive-bayes) | 고전 쪽의 강한 기준선 | — |

## 더 읽을거리
- [20newsgroups 분류기 비교 예제](https://scikit-learn.org/stable/auto_examples/text/plot_document_classification_20newsgroups.html) — 정확도·시간 표.
- [Language Models are Few-Shot Learners (GPT-3)](https://arxiv.org/abs/2005.14165) — 몇 개 예시로 과제를 푸는 접근.
- [OpenAI 프롬프트 엔지니어링 가이드](https://developers.openai.com/api/docs/guides/prompt-engineering) — few-shot·분류 프롬프트 예.
