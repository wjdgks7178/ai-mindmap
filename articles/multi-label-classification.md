# 다중 라벨 분류

> 한 입력(문장·문서)에 **라벨을 여러 개 동시에** 붙일 수 있는 분류. "음식은 맛있는데 비싸다"는 FOOD와 PRICE **둘 다**에 속한다. 한 라벨만 고르는 다중 클래스 분류와 다르다. SemEval-2014 측면 범주 탐지(SB3)가 대표 사례다.

## 쉽게 말하면
책 분류에서 "소설"과 "역사"를 **둘 중 하나**만 고르게 하면 역사 소설이 곤란하다. 다중 라벨은 책에 **태그를 여러 개** 붙이는 방식이다. 리뷰 한 문장에 여러 측면이 섞여 있을 때 이 방식이 필요하다.

## 자세히
(SemEval-2014 Task 4 논문의 SB3 부분을 PDF로 직접 읽고 정리. 2027-01-01.)
- **과제 정의(SB3)**: 식당 리뷰 문장마다 **FOOD, SERVICE, PRICE, AMBIENCE, ANECDOTES/MISCELLANEOUS**(어느 범주에도 속하지 않는 문장) 5개 범주 중 논의되는 것을 **모두** 표시한다. 예: "The restaurant was expensive, but the menu was great" → **PRICE와 FOOD**. 범주 극성(SB4)은 각각 따로(PRICE: negative, FOOD: positive).
- **주석 현실**: 원 데이터(Ganu 외, 2009)의 ANECDOTES와 MISCELLANEOUS는 **구분이 어려워 합쳤다.** AMBIENCE와 ANECDOTES가 애매한 문장("One of my Fav spots in the city")은 **ANECDOTES/MISCELLANEOUS**로 분류하도록 지침을 줬다. 기존 주석과 한 주석자의 **합의도는 92%**(평균 F1).
- **평가**: F1(정밀도·재현율의 조화 평균). SB3 최고 점수는 NRC-Canada의 **88.57%**였다.
- **대표 해법 — 원-대-나머지(one-vs-all) 이진 분류기**: NRC-Canada 시스템은 **범주마다 하나씩 이진 SVM 5개**를 썼다(n-gram 특징과 YELP 데이터에서 학습한 '측면 용어-범주' 사전). UNITOR도 SVM 5개. 즉 다중 라벨 문제를 **범주별 '있다/없다' 이진 문제로 분해**했다.
- **데이터 분포 예(표 3)**: 식당 범주별 총 (학습+시험): FOOD 1,650(1,232+418), ANECD./MISC. 1,366, SERVICE 769, AMBIENCE 549, PRICE 404. 범주 불균형이 있다.
- **설계 요점(일반 원칙)**: ① 출력층이 **softmax(하나만)가 아니라 시그모이드(범주별 독립)** ② 임계값을 범주별로 조정 ③ 평가는 **micro/macro F1** ④ LLM에서는 `enum`의 **배열(`array` of enum)** 로 여러 범주를 받는다([enum 제약 출력](#enum-constrained-output)).

## 그림으로 보기
```mermaid
flowchart TD
  S["The restaurant was expensive,<br/>but the menu was great"] --> P["PRICE ✔"]
  S --> F["FOOD ✔"]
  S --> V["SERVICE ✘"]
  S --> A["AMBIENCE ✘"]
```
```mermaid
flowchart LR
  I["입력 문장"] --> C1["이진 분류기: FOOD?"]
  I --> C2["이진 분류기: PRICE?"]
  I --> C3["이진 분류기: SERVICE?"]
  I --> C4["이진 분류기: AMBIENCE?"]
  I --> C5["이진 분류기: MISC?"]
  C1 --> O["라벨 집합"]
  C2 --> O
  C3 --> O
  C4 --> O
  C5 --> O
```

## 예시
- 고객센터 티켓 분류: '환불'과 '배송 지연'이 함께 언급된 문의에 두 태그를 모두 붙여 담당 부서 두 곳에 공유.
- 교육: 같은 문장 10개를 다중 클래스(하나만)와 다중 라벨로 각각 분류해 정보 손실을 비교.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 다중 라벨 분류 | 라벨 여러 개 가능 |
| 다중 클래스 분류 | 라벨 중 정확히 하나 |
| 이진 분류 | 있다/없다 |
| [측면 범주](#aspect-category) | SB3의 라벨 공간 |
| [측면 범주 탐지](#aspect-category-detection) | 다중 라벨로 푸는 대표 과제 |

## 더 읽을거리
- [SemEval-2014 Task 4 (ACL Anthology)](https://aclanthology.org/S14-2004/) — SB3 정의, 분포, 상위 시스템(PDF 직접 읽음).
