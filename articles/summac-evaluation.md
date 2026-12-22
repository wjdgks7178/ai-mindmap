# SUMMAC 요약 평가

> 1998년 미국 정부 지원으로 열린 **요약 시스템 평가 행사(SUMMAC)**. 요약기를 하나의 과제(예: 문서 분류·관련성 판정에 요약이 도움이 되는가)에서 외부 평가로 비교했다. MMR 논문은 단일 문서 요약 결과가 SUMMAC의 최근 결과로 뒷받침된다고 언급한다.

## 쉽게 말하면
요약이 잘 됐는지는 요약 문장이 예쁜지가 아니라 "그 요약만 읽고도 원문을 분류·판단할 수 있는가"로 재야 한다는 발상의 평가 행사다. MMR이 처음 발표된 시기(1998)에 요약 연구가 이런 공동 평가로 비교되기 시작했다는 맥락을 알려 준다.

## 자세히
**확인한 범위**: 이 노드는 아래 한 쪽짜리 초록 페이지만 읽었다. SUMMAC 행사 자체의 과제 구성이나 점수는 확인하지 못했다.
- **MMR 논문(Carbonell & Goldstein, SIGIR '98 포스터, 페이지 직접 읽음)**: "The Use of MMR, Diversity-Based Reranking for Reordering Documents and Producing Summaries". 질의 관련성과 정보의 **참신성(중복 감소)**을 결합하는 **Maximal Marginal Relevance(MMR)**를 제안하고, 검색 결과 재정렬과 요약용 문단 선택에 적용했다. 저자들은 문서 검색과 단일 문서 요약에서 일부 이득을 보고하며, **가장 뚜렷한 이득은 비중복 다중 문서 요약**을 만들 때로, 비-MMR 문단 선택보다 낫다고 말한다.
- **SUMMAC 언급**: 초록은 단일 문서 요약 결과가 **SUMMAC 회의에서의 최근 결과로 뒷받침된다**고 적어, 그 회의가 요약 시스템 평가였다고 설명한다(페이지의 "evaluated summarization systems" 설명).
- **노드 설명과의 관계**: 이 노드의 요약 문구("1998년 요약 시스템 정부 평가")는 이전 글에서 들어온 것이며 이 페이지만으로 "정부 평가"라는 점은 확인되지 않는다. 주최·과제·참여 팀은 별도 출처(SUMMAC 보고서)를 확인해야 한다.
- **MMR 맥락**: MMR은 요약에서 이미 고른 문장과 겹치지 않는 문장을 고르는 데서 시작해 오늘날 RAG 검색 결과 다양화([RAG에서의 MMR](#mmr-in-rag))까지 쓰인다. 평가 관점에서는 "중복 없는 요약"을 어떻게 측정할지가 핵심이고, 외부 과제 기반 평가가 한 방법이다.

## 그림으로 보기
```mermaid
flowchart LR
    Q["질의"] --> R["후보 문단 순위"]
    R --> M["MMR: 관련성 + 비중복"]
    M --> S["요약 문단 선택"]
    S --> E["외부 평가(예: SUMMAC)"]
```
```mermaid
flowchart TD
    A["요약 평가 방식"] --> B["내재적: 요약 품질 자체"]
    A --> C["외재적: 과제 수행에 도움이 되는가"]
```

## 예시
다중 문서 뉴스 요약에서 같은 사건을 다룬 기사 5개의 문장 후보를 모아 MMR로 문장을 고르면, 같은 사실을 반복하는 문장은 건너뛰고 서로 다른 사실을 담은 문장이 선택된다. 이를 "요약만 읽고 기사 분류가 가능한가"로 평가하면 외재적 평가에 해당한다.

## 헷갈리는 것과 비교
| 개념 | 설명 |
|---|---|
| SUMMAC | 1998년 요약 시스템 평가 회의(이 글에서는 이름과 성격만 확인) |
| MMR | 관련성과 비중복을 결합한 재순위 기법 |
| 내재적 평가 | 요약 품질을 직접 평가 |
| 외재적 평가 | 후속 과제 성능으로 평가 |

## 더 읽을거리
- [SIGIR'98 posters: The Use of MMR, Diversity-Based Reranking (초록 페이지)](https://people.eng.unimelb.edu.au/ammoffat/sigir98/abstracts/carbonell.html) — 직접 읽음.
- [The Use of MMR, Diversity-Based Reranking (PDF, CMU)](https://www.cs.cmu.edu/~jgc/publication/MMR_DiversityBased_Reranking_SIGIR_1998.pdf) — 검색 결과로만 확인.
