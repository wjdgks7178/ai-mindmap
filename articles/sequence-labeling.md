# 순차 라벨링

> 문장의 **각 단어(토큰)에 태그를 하나씩 붙이는** 작업. 개체명 인식, 청킹, **측면 용어 추출**에 쓰이며 대표 표기법이 **IOB(BIO) 태깅**이다. "어디서 시작하고 어디서 끝나는지"를 B·I·O로 표시한다.

## 쉽게 말하면
교과서에 형광펜을 칠하듯, 문장의 단어마다 "여기서 시작(B)", "이어짐(I)", "해당 없음(O)"을 표시한다. 문장 전체에 라벨 하나를 붙이는 분류와 달리 **단어 단위**로 경계를 표시해서 "배터리 수명"처럼 여러 단어로 된 용어를 정확히 잘라낼 수 있다.

## 자세히
(Wikipedia 「Inside–outside–beginning (tagging)」과 SemEval-2014 Task 4 과제 정의를 직접 읽고 정리. 2027-01-01.)
- **IOB 태깅(1995년 제안)**: **B-**는 덩어리의 **첫 토큰**, **I-**는 덩어리 **안쪽** 토큰, **O**는 덩어리 **밖** 토큰. 문서의 청킹 예: `The(B-NP) morning(I-NP) flight(I-NP) from(B-PP) Denver(B-NP) has(B-VP) arrived(I-VP)`. 명사구만 표시하면 나머지는 O.
- **BIOES**(=BILOU, BMEWO): B·I·**E**(끝)·**S**(단일 토큰)·O. 두 토큰 이상은 B로 시작하고 E로 끝난다. 경계를 더 명확히 한다.
- **측면 용어 추출(SemEval-2014 SB1)에 적용(예시는 직접 만든 것)**: "The battery life is great but the price is high"에서 측면 용어가 "battery life"와 "price"라면 `The(O) battery(B-ASP) life(I-ASP) is(O) great(O) but(O) the(O) price(B-ASP) is(O) high(O)`. 용어가 어디서 시작·끝나는지가 태그로 표현된다([측면 용어 추출](#aspect-term-extraction)).
- **한계(문서)**: **중첩**(예: 중첩된 개체명)을 표현할 수 없고 **메타데이터를 넣을 자리**가 없다. 그래서 확장된 IOB 유사 형식이 많이 생겨 **호환성이 떨어진다**. 더 풍부한 표현으로 XML·JSON·s-식이 제안된다.
- **모델(일반 지식)**: 과거에는 CRF, BiLSTM-CRF, 오늘은 **트랜스포머 인코더의 토큰별 분류**가 흔하다. GECToR처럼 오류 교정도 토큰별 태깅으로 푼다([GECToR 태깅 방식](#gector-tagging-gec)). 반면 LLM 프롬프트로는 **JSON 목록**으로 용어를 직접 뽑기도 한다.

## 그림으로 보기
```mermaid
flowchart LR
  S["The battery life is great"] --> T["토큰화"]
  T --> M["토큰별 분류 모델"]
  M --> L["O / B-ASP / I-ASP / O / O"]
  L --> E["span 복원: battery life"]
```
```mermaid
flowchart TD
  BIO["BIO: B·I·O"] --> BIOES["BIOES: + E·S"]
  BIO --> X["한계: 중첩·메타데이터 표현 불가"]
```

## 예시
- 리뷰 "음식은 맛있는데 배달 시간이 길다" → `음식(B-ASP) ... 배달(B-ASP) 시간(I-ASP) ...`처럼 표시해 측면 용어 목록 [음식, 배달 시간]을 얻는다.
- 교육: 수강생이 직접 문장 5개에 BIO 태그를 달아 서로 경계가 다른 곳을 찾는다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 순차 라벨링 | 토큰마다 태그를 붙임 |
| 문장 분류 | 문장 전체에 라벨 하나 |
| [측면 용어 추출](#aspect-term-extraction) | 순차 라벨링으로 푸는 대표 과제 |
| [enum 제약 출력](#enum-constrained-output) | LLM이 목록 안의 값만 출력하는 방식 |
| [GECToR 태깅](#gector-tagging-gec) | 교정 태그를 토큰마다 예측 |

## 더 읽을거리
- [Inside–outside–beginning (tagging) (Wikipedia)](https://en.wikipedia.org/wiki/Inside%E2%80%93outside%E2%80%93beginning_(tagging)) — B·I·O와 BIOES(직접 읽음).
- [SemEval-2014 Task 4 (ACL Anthology)](https://aclanthology.org/S14-2004/) — 측면 용어 추출 정의(PDF 직접 읽음).
