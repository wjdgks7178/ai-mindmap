# c-TF-IDF

> **클래스 기반 TF-IDF**. 군집(클래스) 하나를 **문서 하나로 합쳐** 단어 점수를 매기는 방식으로, BERTopic이 각 주제를 대표하는 단어를 고를 때 쓴다. "이 군집에서는 많이 나오고 다른 군집에서는 드문 단어"가 높은 점수를 받는다.

## 쉽게 말하면
리뷰 3,000개를 '배송', '맛', '가격' 세 묶음으로 나눴다고 하자. 각 묶음을 **하나의 긴 글**로 이어 붙인 뒤 "이 묶음을 가장 잘 대표하는 단어"를 뽑는다. 모든 묶음에 흔한 단어는 점수가 깎이고, 한 묶음에서만 두드러지는 단어가 올라온다.

## 자세히
(BERTopic 공식 문서의 알고리즘 페이지와 논문 초록(arXiv 2203.05794, 2022-03)을 읽고, 계산 예시는 이 루틴에서 직접 실행. 2027-01-01.)
- **BERTopic에서의 위치**: ① 문서 임베딩 → ② UMAP으로 차원 축소 → ③ HDBSCAN으로 군집 → ④ 군집별로 문서를 합쳐 단어 수 세기(CountVectorizer, 클래스 크기 차이를 L1 정규화) → ⑤ **c-TF-IDF로 주제 단어 점수** → ⑥ (선택) KeyBERTInspired·MMR·LLM 등으로 대표 단어를 다듬기.
- **공식(문서 설명 기준)**: `tf` = 클래스 안 단어 빈도(L1 정규화), `idf` = log(1 + **클래스당 평균 단어 수** / **전체 클래스에서 그 단어의 총 빈도**), 점수 = tf × idf. 문서는 이것이 **고전 TF-IDF와 다르다**고 명시한다.
- **직접 계산한 예(장난감 데이터, 영어 단어로 표기)**:
  - 배송 클래스: `delivery late delivery box damaged late courier` / 맛: `tasty fresh tasty sweet fresh late` / 가격: `price expensive price cheap sweet`. 클래스당 평균 단어 수 A = 6.
  - 결과 상위 단어 — 배송: delivery 0.396, **late 0.314**, box 0.278 / 맛: tasty 0.462, fresh 0.462, sweet 0.231 / 가격: price 0.555, expensive 0.389, cheap 0.389.
  - `late`는 배송(28.6%)과 맛(16.7%) 두 클래스에 등장해 idf가 1.099로 `delivery`(1.386)보다 낮다. 여러 클래스에 퍼진 단어는 **대표성이 깎인다.**
- **특징**: 군집 수가 바뀌어도 계산이 싸고(이미 센 단어 수만 재계산), **군집 대표 단어를 즉시 만들어** 토픽 라벨링의 출발점이 된다. 다만 조사·어미가 많은 한국어는 **형태소 분석이나 토크나이저 설정**이 품질을 좌우한다(일반 원칙).
- **한계**: 단어 빈도 기반이라 **의미가 같은 다른 표현**은 분리되고, 의미 수준의 라벨은 LLM 정제 단계가 필요하다.

## 그림으로 보기
```mermaid
flowchart LR
  D["군집별 문서 합치기"] --> C["단어 수 세기<br/>L1 정규화"]
  C --> T["tf: 클래스 내 빈도"]
  C --> I["idf: log(1 + 평균 단어 수 / 전체 빈도)"]
  T --> W["점수 = tf × idf"]
  I --> W
  W --> K["군집별 대표 단어"]
```
```mermaid
flowchart TD
  L["late: 배송·맛 두 곳에 등장"] --> L1["idf 1.099 (낮음)"]
  DL["delivery: 배송에만"] --> D1["idf 1.386 (높음)"]
```

## 예시
- 리뷰 분석: HDBSCAN이 만든 군집마다 c-TF-IDF 상위 10단어를 보면 '배송 지연', '포장 파손' 같은 주제를 바로 읽을 수 있다.
- 교육: 직접 작은 코퍼스를 만들어 클래스별로 합친 뒤 어떤 단어가 올라오는지 손으로 계산해 보는 실습.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| c-TF-IDF | **군집 단위**로 단어 대표성을 계산 |
| 일반 TF-IDF | **문서 단위**로 계산 |
| [UMAP](#umap) | 군집 전에 차원을 줄이는 단계 |
| [HDBSCAN](#hdbscan) | 군집을 만드는 단계 |
| [BERTopic](#bertopic) | 이 모두를 잇는 파이프라인 |

## 더 읽을거리
- [BERTopic — The Algorithm (공식 문서)](https://maartengr.github.io/BERTopic/algorithm/algorithm.html) — 6단계와 c-TF-IDF 설명(직접 읽음).
- [BERTopic: Neural topic modeling with a class-based TF-IDF procedure (arXiv 2203.05794)](https://arxiv.org/abs/2203.05794) — 논문 초록(직접 읽음).
