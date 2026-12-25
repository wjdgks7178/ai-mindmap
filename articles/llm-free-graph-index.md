# LLM 없는 그래프 색인

> 지식 그래프를 만들 때 개체·관계 추출을 LLM이 아니라 **전통적 NLP(명사구 추출, 공기 관계)** 로 처리해 색인 비용을 크게 줄이는 방식. GraphRAG의 Fast 방식이 대표다.

## 쉽게 말하면
논문 수천 편에서 핵심어와 "같은 문단에 같이 나온 단어쌍"을 기계적으로 뽑아 연결망을 만드는 것이다. 사람이 읽고 관계를 설명하는(LLM) 것보다 훨씬 싸고 빠르지만 연결망이 다소 엉성하다.

## 자세히
(Microsoft GraphRAG 문서 "Indexing methods" 직접 확인 2026-12)
- **Standard**(기본, `--method standard`): 개체·관계 추출, 요약, 커뮤니티 보고서까지 **모든 추론을 LLM**이 한다. 개체·관계에 풍부한 설명이 붙는다.
- **Fast**(`--method fast`): LLM 작업 상당 부분을 NLP로 대체.
  - **개체**: 기본은 NLTK+정규식(또는 spaCy)으로 뽑은 **명사구**. 설명 없음.
  - **관계**: 같은 텍스트 단위에 함께 나온 개체 쌍의 **공기(co-occurrence)**. 설명 없음.
  - **개체·관계 요약은 불필요**. 단 **커뮤니티 보고서는 여전히 LLM**이 생성.
  - 공기 그래프를 잘 만들려면 **청크를 훨씬 작게(50~100토큰)** 한다.
- **비용(문서)**: 그래프 추출이 색인 비용의 **약 75%**로 추정되어 Fast는 "훨씬 저렴"하다. 대신 그래프가 **더 잡음이 많고** GraphRAG 밖에서 덜 유용하다.
- **선택 기준(문서)**: 고충실도 개체와 그래프 탐색이 중요하면 Standard, **글로벌 검색으로 요약형 질문**에 답하는 것이 주목적이면 Fast가 낮은 LLM 비용으로 좋은 요약을 준다.
- **이 지도의 정리**: 파일럿은 Fast로 빠르게 비용을 가늠한 뒤, 질의 품질이 부족한 코퍼스만 Standard로 올리는 단계적 접근이 현실적이다([색인 비용 추정](#indexing-cost-estimation)).

## 그림으로 보기
```mermaid
flowchart LR
  T["텍스트 청크 50~100토큰"] --> N["NLP: 명사구 추출"]
  N --> C["같은 청크 공기 → 관계"]
  C --> G["잡음 있는 그래프"]
  G --> R["LLM: 커뮤니티 보고서만"]
```

## 예시
```bash
graphrag index --method fast --root ./project
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| Standard 색인 | LLM이 개체·관계·요약 모두 |
| Fast(LLM 없는 그래프) | NLP로 추출, 보고서만 LLM |
| 벡터 RAG | 그래프 없이 청크 임베딩 검색 |
| [색인 비용](#graphrag-indexing-cost) | 두 방식을 비교하는 비용 문제 |

## 더 읽을거리
- [GraphRAG: Indexing methods](https://microsoft.github.io/graphrag/index/methods/) — Standard vs Fast(직접 읽음).
