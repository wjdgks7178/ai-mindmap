# Spärck Jones와 idf의 기원

> 1972년 영국 컴퓨터·정보 과학자 **카렌 스파르크 존스(Karen Spärck Jones, 1935~2007)**가 논문 "A Statistical Interpretation of Term Specificity and Its Application in Retrieval"에서 **역문서 빈도(idf)**를 제안했다. 오늘날 검색 엔진 가중치의 뿌리다.

## 쉽게 말하면
"흔한 단어는 문서를 구별하는 힘이 약하고, 드문 단어는 강하다"는 직관에 처음으로 통계적 형태를 준 사람이다. 지금 우리가 검색창에 질문을 칠 때 결과 순위의 밑바탕에 이 아이디어가 깔려 있다.

## 자세히
(Wikipedia "Karen Spärck Jones", "tf–idf" 기준)
- **핵심 아이디어**: 용어의 **특이성(specificity)**은 그 용어가 등장하는 문서 수의 **역함수**로 수량화할 수 있다 — 그녀의 문장을 위키가 인용한 형태("The specificity of a term can be quantified as an inverse function of the number of documents in which it occurs.").
- **인물**: 1935-08-26 영국 허더즈필드 출생, 2007-04-04 사망(71세). 케임브리지 거튼 칼리지에서 역사를 공부하고 케임브리지 언어 연구반(Cambridge Language Research Unit)을 거쳐 1974년 케임브리지 컴퓨터 연구소에 합류해 2002년 은퇴.
- **다른 업적**: 1964년의 *Synonymy and Semantic Classification*은 자연어 처리의 기초 업적으로 여겨진다. 컴퓨팅에서 여성의 참여를 옹호했고 "Computing is too important to be left to men"이라는 말로 알려져 있다.
- **수상(위키 기준)**: 살턴상(1988), AAAI 석학회원(1993), ACL 평생공로상(2004), ACM–AAAI 앨런 뉴얼상(2006), BCS 러브레이스 메달(2007, 여성 최초). 2008년부터 NLP·정보검색 연구를 기리는 Karen Spärck Jones Award가 있다.
- **idf의 이론적 정당화**: 실무에서는 잘 작동했지만 이론적 근거는 수십 년간 논쟁이었다. 확률적·정보 이론적 설명이 제안되었고 최근 자료는 tf-idf 변형을 피셔 정확 검정과 연결한다(위키 요약).
- **이후**: tf와 곱해 tf-idf가 되고([tf 변형](#tf-variants)), 개량되어 BM25 같은 현대 검색의 기반이 된다([BM25](#bm25-parameters-tuning)). 신경망 시대에도 키워드 검색 기준선으로 쓰인다.

## 그림으로 보기
```mermaid
flowchart LR
    A["1964<br/>Synonymy and Semantic Classification"] --> B["1972<br/>idf 제안"]
    B --> C["tf-idf 가중치"]
    C --> D["BM25 등 현대 검색"]
```

## 예시
말뭉치 1,000개 문서에서 "the"는 1,000개 모두, "mitochondria"는 3개에만 등장한다. 스파르크 존스의 직관에 따르면 "mitochondria"가 문서를 구별하는 힘이 훨씬 크므로 가중치가 높다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| idf | 흔한 단어를 낮추는 가중치(1972) |
| tf-idf | tf × idf의 곱 |
| BM25 | tf 포화·길이 보정을 더한 현대 변형 |
| [Bag-of-Words](#bag-of-words) | tf-idf가 정제하는 기본 표현 |

## 더 읽을거리
- [Karen Spärck Jones — Wikipedia](https://en.wikipedia.org/wiki/Karen_Sp%C3%A4rck_Jones) — 생애·업적(열어서 읽음)
- [tf–idf — Wikipedia](https://en.wikipedia.org/wiki/Tf%E2%80%93idf) — idf 기원과 이론 논쟁(열어서 읽음)
