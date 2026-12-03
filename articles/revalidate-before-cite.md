# 인용 전 재검증

> 답변을 사용자에게 보여 주기 직전에 **인용한 문서가 아직 있고, 내용이 바뀌지 않았고, 사용자에게 권한이 있는지** 다시 확인하는 단계다. 검색 때 맞았던 근거가 응답 때도 맞는다는 보장을 만든다.

## 쉽게 말하면
기사에 "○○ 보고서 12쪽에 따르면"이라고 쓰고 인쇄 직전에 보고서 12쪽이 아직 그 내용인지 다시 펼쳐 보는 것이다. 취재 때는 맞았어도 그 사이 보고서가 개정됐을 수 있다.

## 자세히
(DEV 글 한 편과 GitHub 데모 저장소를 직접 읽었다. 둘 다 개인·소규모 자료이며 설계안이다. 검색 시점과 응답 시점 사이의 틈을 다루는 "확인 시점-사용 시점(TOCTOU)"이라는 용어는 읽은 자료에 없고 글쓴이가 붙인 개념이다.)
- **런타임 검증기(DEV 글 직접 읽음)**: 생성된 답변의 **모든 주장-인용 쌍**을 검사한다. ① **범위 확인(기계적)**: 인용된 텍스트가 저장된 오프셋에서 원본 문서에 실제로 있는가 ② **함의 확인(LLM)**: 그 구절이 주장을 뒷받침하는가(작고 싼 모델 호출의 예/아니오).
- **인용마다 저장하는 것(같은 글)**: `doc_id`·`chunk_id`, 정규 텍스트 안의 `char_start`·`char_end`, 문자 그대로의 `span.text`, 원본 바이트의 **SHA-256 `doc_hash`**, 오프셋 버전을 매기는 `extraction_pipeline`(재 OCR 시 새 버전), `pdf_locator`(쪽·상자), 나중에 검색을 재현하기 위한 `index_version`·`embedding_model`.
- **낡은 인용 처리(같은 글)**: 문서가 바뀌었으면 검증기가 문서를 다시 읽어 해시를 저장된 `doc_hash`와 비교한다. 불일치하면 "해시 불일치 — 인용 이후 원본 변경"으로 사용자가 보기 **전에** 표시한다(글의 예제 코드는 8자 접두사만 비교하므로 전체 해시 비교가 더 엄격하다). 오프셋이 안 맞으면 "구절이 오프셋과 다름", 구절은 있는데 주장을 뒷받침하지 않으면 "주장이 구절에 함의되지 않음". 실패한 인용은 **숨기지 말고 회색 처리나 "미검증" 배지**로 보이게 하라고 한다(조용히 사라지는 인용을 감사자가 가장 먼저 본다).
- **캐시 문제(GitHub 데모 직접 읽음)**: 질문만 키로 쓰는 캐시는 원본이 30일→45일로 바뀐 뒤에도 TTL이 끝날 때까지 **옛 답과 무효 인용**을 돌려준다. 키에 **원본 스냅샷 SHA-256·정규화한 질문 해시·생성기 버전**을 넣으면 원본이 바뀌는 즉시 캐시가 빗나가 새 근거로 답한다. 저장소는 이것이 작은 로컬 서버 한 대에서만 확인됐고 성능 주장은 없으며, **TTL만으로는 인용 정확성을 보장할 수 없다**고 한다.
- **해시의 한계(검색 요약, HackMD 글, 직접 열지 않음)**: 해시는 **신뢰할 수 있는 기록된 요약값**과 일치함만 증명한다. 공격자가 저장 텍스트와 요약값을 함께 바꾸면 소용없으므로 증거 저장소에 접근 통제가 필요하다.
- **남는 틈(해석)**: 검증 후 사용자가 읽을 때까지 또 바뀔 수 있다. 막으려면 응답에 검증 시각과 리비전을 표시하고([RAG 스냅샷 격리](#snapshot-isolation-rag)), 중요한 용도에는 열람 시점 재확인을 둔다. 권한은 [오래된 권한 유출](#stale-permission-leak)처럼 실시간 확인한다.

## 그림으로 보기
```mermaid
sequenceDiagram
  participant G as 답변 생성
  participant V as 검증기
  participant S as 원본
  participant U as 사용자
  G->>V: 주장-인용 쌍
  V->>S: 문서 존재·해시·권한 확인
  S-->>V: 현재 doc_hash
  V->>V: 저장된 doc_hash와 비교, 구절·함의 확인
  V-->>U: 검증된 인용 / "미검증" 표시
```
```mermaid
flowchart TD
  C["인용"] --> E{"원본에 존재?"}
  E -->|"아니오"| X["미검증 표시"]
  E -->|"예"| H{"해시 일치?"}
  H -->|"아니오"| X
  H -->|"예"| P{"권한 OK?"}
  P -->|"아니오"| X
  P -->|"예"| OK["검증됨"]
```

## 예시
```python
def verify(citation, source):
    doc = source.load(citation.doc_id)
    if sha256(doc.bytes).hexdigest() != citation.doc_hash:
        return "stale: 원본이 인용 이후 변경됨"
    if doc.text[citation.char_start:citation.char_end] != citation.span_text:
        return "span 불일치"
    return "ok"
```
- 업무 장면: 법무 챗봇이 약관 조항을 인용할 때, 답변을 보여 주기 직전에 조항 해시를 원본과 대조해 개정되었으면 "개정됨 — 재검색" 배지를 붙인다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 인용 전 재검증 | 응답 직전 존재·해시·권한 확인 |
| [검색 시점 원본 확인](#retrieval-time-source-verification) | 모델에 넘기기 전 원본 존재 확인 |
| [스냅샷 격리](#snapshot-isolation-rag) | 요청 중 리비전 고정 |
| 사실 검증 | 주장이 참인지(원본 일치와 별개) |

## 더 읽을거리
- [The 3 RAG Citation Patterns (DEV)](https://dev.to/gabrielanhaia/the-3-rag-citation-patterns-one-regulators-accept-one-users-read-one-nobody-should-ship-5d17) — 주장-인용 검증기와 저장 필드(직접 읽음).
- [rag-citation-cache-demo (GitHub)](https://github.com/ohyoseok92/rag-citation-cache-demo) — 질문 키 캐시의 낡은 인용과 스냅샷 해시 키(직접 읽음, 소규모 데모).
