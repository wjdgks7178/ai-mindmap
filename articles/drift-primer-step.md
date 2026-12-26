# DRIFT Primer

> GraphRAG의 DRIFT 검색의 **첫 단계**. 질의와 가장 관련 있는 상위 K개 **커뮤니티 보고서**를 보고 넓은 초기 답과 **후속 질문들**을 만들어, 이후 국소 검색이 파고들 방향을 정해 준다.

## 쉽게 말하면
백과사전 문제를 풀 때 먼저 목차와 장별 요약(커뮤니티 보고서)을 훑어 "대략 이런 얘기겠군" 하는 초안 답을 쓰고, 그 초안에서 "이 부분은 더 찾아봐야 한다"는 질문 목록을 만든다. Primer가 그 첫 훑어보기와 질문 목록 만들기다.

## 자세히
- **DRIFT 검색 개요**(Microsoft GraphRAG 공식 문서 + Microsoft Research 블로그 직접 읽음, 2026-12): 전역(global) 검색과 국소(local) 검색을 결합한 방식으로 세 단계다. **Primer → Follow-Up → Output**.
- **Primer 단계**: 사용자 질의를 의미적으로 가장 관련 있는 **상위 K개 커뮤니티 보고서**와 비교한다. 블로그는 **HyDE(가상 문서 임베딩)** 로 질의를 확장해 재현율을 높인다고 설명한다(공식 문서 페이지에는 HyDE 언급이 없음). 결과물은 ① **넓은 초기 답변** ② **여러 후속 질문**이다. 후속 질문은 이후 탐색을 조종한다.
- **왜 필요한가**: 그래프 전체를 요약해 답하는 전역 검색은 자원이 많이 든다고 블로그가 지적한다. Primer는 전체 대신 **관련 커뮤니티 보고서 몇 개**만 써서 큰 그림을 얻고, 세부는 국소 검색에 맡긴다.
- **이후 단계**: Follow-Up은 후속 질문마다 국소 검색 변형을 실행해 중간 답과 새 후속 질문을 만들고, 종료 조건(현재 2회 반복)까지 반복한다. 출력은 관련도 순으로 정리된 **질문-답 계층**이다. 확장 여부 신호는 [확신 표시](#confidence-glyph).
- **성능 주장(Microsoft 보고)**: AP 뉴스 기사 5천 건 이상에 대한 "국소" 질문 50개를 LLM으로 평가했을 때 GraphRAG 국소 검색 대비 포괄성에서 78%, 다양성에서 81% 앞섰다. 효율 측정치는 글에 없고 효율 개선은 향후 계획으로만 언급된다.
- **한계**: 평가 질문이 50개로 적고 LLM 판정이라 일반화에 주의가 필요하다. K 값·반복 횟수 같은 하이퍼파라미터는 문서의 설정으로 조정한다.

## 그림으로 보기
```mermaid
flowchart TD
  Q["질의"] --> H["HyDE 확장(블로그 설명)"]
  H --> R["상위 K 커뮤니티 보고서 선택"]
  R --> A["넓은 초기 답"]
  R --> F["후속 질문 목록"]
  F --> L["Follow-Up: 국소 검색으로 파고들기"]
  A --> O["최종 질문-답 계층"]
  L --> O
```

## 예시
"우리 공급망에서 가장 위험한 협력사 관계는?" 질의에 Primer가 공급망 커뮤니티 보고서 5개를 읽고 "아시아 부품 조달 집중" 같은 큰 그림 답을 쓰고, "특정 협력사 X의 대체처가 있나?" 같은 후속 질문을 만든다. Follow-Up이 X 주변 엔티티·관계를 국소 검색으로 확인한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 전역 검색 | 모든 커뮤니티 보고서를 map-reduce로 요약. 비쌈 |
| 국소 검색 | 질의 관련 엔티티 주변 정보 |
| DRIFT Primer | 상위 K개 보고서로 초안+후속 질문 |
| [GraphRAG DRIFT 검색](#graphrag-drift-search) | Primer가 속한 전체 방식 |

## 더 읽을거리
- [GraphRAG DRIFT Search 문서](https://microsoft.github.io/graphrag/query/drift_search/) — 단계와 클래스 구성.
- [Introducing DRIFT Search — Microsoft Research](https://www.microsoft.com/en-us/research/blog/introducing-drift-search-combining-global-and-local-search-methods-to-improve-quality-and-efficiency/) — HyDE·성능 주장.
