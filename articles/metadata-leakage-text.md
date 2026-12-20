# 텍스트의 메타데이터 누수

> 분류 정확도가 높게 나오지만 사실은 글의 내용이 아니라 헤더·서명·인용 형식 같은 부수 단서를 외운 결과일 때, 이를 메타데이터 누수(leakage)라고 한다.

## 쉽게 말하면
시험 문제 풀이는 안 하고 답안지 맨 위의 반 번호만 보고 점수를 맞히는 것과 같다. 시험장에서는 만점이지만 다른 학교에 가면 아무것도 모른다. 모델이 "주제"가 아니라 "누가 어디서 보냈는지"로 맞히면 현장에서 무너진다.

## 자세히
(scikit-learn 20 newsgroups 문서 기준)
- **누수 경로**: ① 헤더(`NNTP-Posting-Host:`, `Distribution:` 등이 그룹마다 다르게 나타남) ② 소속(대학 이메일 여부) ③ 인용 관습("In article … wrote:" 때문에 단어 "article"이 유의미해짐) ④ 수집 기간에 활동한 특정 작성자 이름·이메일.
- **원인**: 학습/테스트 분할이 게시 날짜 기준이어도 같은 작성자와 헤더 패턴이 양쪽에 들어가서 모델이 이 흔적만 인식해도 점수가 오른다. 문서의 표현대로 모델이 "주제를 거의 식별하지 않아도" 모두 비슷하게 높은 성능을 낸다.
- **수치**(문서): 4개 카테고리, `MultinomialNB(alpha=.01)` + TF-IDF. 메타데이터를 둔 채 학습·평가 macro F1 0.88213, 테스트에서만 제거하면 0.77310, 학습·테스트 모두 제거하면 0.76995. 무작위로 섞어 나눈 분할은 같은 분류기에서 약 0.88로 훨씬 높게 나온다.
- **방지**: `fetch_20newsgroups(remove=('headers','footers','quotes'))`로 제거하고 평가한다(문서가 현실적인 점수를 위해 권장). 예제에서는 제거 전 "caltech"가 무신론 그룹의 상위 예측 단어였다가(인용 속 이메일 주소 때문) 제거 후 "don", "people", "say", "religion"으로 바뀐다.
- **일반 교훈**(해석): 시간·작성자·출처 기준으로 분할하고, 상위 가중치 단어를 눈으로 확인한다.

## 그림으로 보기
```mermaid
flowchart LR
    T["게시글"] --> M["메타데이터: 헤더·서명·인용"]
    T --> C["본문 내용"]
    M --> X["모델이 몰래 활용 (누수)"]
    C --> Y["진짜 주제 학습"]
    X --> S["높은 점수, 현장에서 하락"]
```
```mermaid
flowchart TD
    A["메타 포함 F1 0.88"] --> B["테스트만 제거 0.77"]
    B --> C["학습·테스트 모두 제거 0.77"]
```

## 예시
```python
from sklearn.datasets import fetch_20newsgroups
data = fetch_20newsgroups(subset='test', remove=('headers','footers','quotes'))
```
사내 고객 문의 분류기를 만들 때 이메일 서명 "○○팀 드림"이나 접수 채널 태그가 라벨과 겹치면 같은 누수가 생긴다. 상위 가중치 단어를 출력해 수상한 단어(이메일 도메인, 서명)가 있는지 점검한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 메타데이터 누수 | 부수 단서로 정답을 맞힘 |
| 과적합 | 학습 데이터에만 맞춤 (누수는 평가도 오염될 수 있음) |
| 데이터 누수(일반) | 평가 정보가 학습에 새는 것 전반 |
| [텍스트 분류](#text-classification) | 누수가 자주 생기는 과제 |

## 더 읽을거리
- [scikit-learn 실제 데이터셋 (20 newsgroups)](https://scikit-learn.org/stable/datasets/real_world.html) — 누수 원인과 F1 비교.
- [20newsgroups 문서 분류 예제](https://scikit-learn.org/stable/auto_examples/text/plot_document_classification_20newsgroups.html) — 메타 제거 후 분류기 비교.
