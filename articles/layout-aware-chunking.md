# 레이아웃 기반 청킹

> 문서를 일정 글자 수로 뚝뚝 자르지 않고 **제목·문단·표·목록 같은 구조 경계를 따라** 나누고, 각 조각에 상위 제목·캡션 메타데이터를 붙이는 RAG 전처리 방식.

## 쉽게 말하면
책을 가위로 정확히 300자마다 자르면 문장도 표도 중간에서 잘린다. 목차 단위로 장·절을 따라 자르고 각 조각 위에 "○장 ○절" 이름표를 붙이면, 나중에 한 조각만 꺼내 읽어도 맥락을 알 수 있다.

## 자세히
(Docling 공식 청킹 개념 문서 기준)
- **HierarchicalChunker**: 문서 구조를 따른다. 감지된 요소(문단·표·그림 등)마다 청크 하나를 만들고, 기본으로는 **목록 항목만** 병합한다(`merge_list_items`로 끌 수 있음). 헤더·캡션 같은 문서 메타데이터를 청크에 붙인다.
- **HybridChunker**: 계층 청킹 결과에서 출발해 **토크나이저를 인식하는** 보정을 한다. 임베딩 모델과 같은 토크나이저를 쓰는 것이 이상적.
  - 분할 패스: 토큰 한도를 넘는 청크만 쪼갠다.
  - 병합 패스: 같은 제목·캡션을 공유하는 너무 작은 연속 청크를 합친다(기본 켜짐, `merge_peers`로 끔).
  - 표: 표가 쪼개질 때 각 조각에 헤더를 반복(`repeat_table_header`, 기본 True). 넘칠 때 헤더를 뺄지는 `omit_header_on_overflow`(기본 False).
- **contextualize(chunk)**: 메타데이터(제목 경로 등)를 합친 문자열을 돌려줘 **임베딩·생성 입력**으로 쓴다.
- **왜 효과적인가**: ① 표·목록이 중간에서 안 잘린다 ② 청크가 어느 장·절인지 알려 검색 정확도가 오른다(일반적으로 알려진 장점) ③ 토큰 한도를 지켜 임베딩 모델 입력이 잘리지 않는다. 그러나 수치로 효과를 확인한 자료는 이 문서에 없다 — 자기 데이터로 검색 평가를 해야 한다.
- **전제**: [읽기 순서](#reading-order)와 레이아웃 분석이 정확해야 한다. 변환이 틀리면 청킹도 틀린다.

## 그림으로 보기
```mermaid
flowchart LR
    D["Docling 문서 구조"] --> H["HierarchicalChunker<br/>요소별 청크"]
    H --> S["분할: 토큰 한도 초과 청크"]
    H --> M["병합: 같은 제목의 작은 청크"]
    S --> C["contextualize<br/>제목 경로 붙임"]
    M --> C
    C --> E["임베딩 → 벡터 DB"]
```

## 예시
```python
from docling.chunking import HybridChunker
chunker = HybridChunker()          # 임베딩 모델의 토크나이저를 지정하는 것이 이상적
for chunk in chunker.chunk(dl_doc=doc):
    text = chunker.contextualize(chunk)   # 제목 경로 포함 문자열
    index(text)
```
사내 규정집을 "제3장 > 제2절 > 표 3" 같은 경로 메타데이터와 함께 청크로 만들어 검색한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 고정 길이 청킹 | 글자·토큰 수만으로 자름 |
| 레이아웃 기반 청킹 | 구조 경계를 따라 자름 |
| [Docling](#docling) | 구조 정보를 만드는 도구 |
| [RAG 청킹 일반론](#chunking) | 청킹 전략 전체 |

## 더 읽을거리
- [Docling: Chunking 개념](https://docling-project.github.io/docling/concepts/chunking/) — Hierarchical·Hybrid 청커(열어서 읽음)
- [docling-project/docling](https://github.com/docling-project/docling) — 도구 개요
