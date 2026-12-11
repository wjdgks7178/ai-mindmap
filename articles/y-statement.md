# Y-Statement

> 결정을 **한 문장**으로 압축해 적는 경량 ADR 양식. "~의 맥락에서, ~를 마주해, ~로 결정했다. ~를 달성하기 위해, ~를 감수하며"의 틀을 따른다. Zdun 외의 "Sustainable Architectural Decisions"에서 제안됐다.

## 쉽게 말하면
일기 대신 한 줄 메모다. "이 상황에서 이 문제가 있어서 이걸 골랐고, 이득은 이거고 대가는 이거다"를 문장 하나로 말하게 만든다. 길게 쓸 시간이 없을 때도 결정의 핵심만은 남는다.

## 자세히
(adr.github.io ADR 개요·템플릿 페이지 기준)
- **짧은 형식**:
  > In the context of ⟨유스케이스/사용자 스토리⟩, facing ⟨걱정거리⟩ we decided for ⟨선택한 옵션⟩ to achieve ⟨목표 품질⟩, accepting ⟨감수하는 단점⟩.
- **긴 형식**: 위에 **"neglected"(버린 대안 목록)**과 **"because"(추가 근거)**가 붙는다. 출처마다 "and neglected"나 "(and against …)", "accepting that" 등 문구 표기가 조금씩 다르다.
- **출처**: ADR 페이지는 Zdun 외 "Sustainable Architectural Decisions"의 지침을 제안 형식으로 소개한다(템플릿 문장은 별도 템플릿 페이지에 있다). Olaf Zimmermann이 널리 알렸다는 설명도 있으나 원 논문 귀속이 더 신뢰할 만하다.
- **장점**: 쓰기 쉬워 부담이 없고, 코드 주석·PR 설명·MADR의 "Decision Outcome" 요약으로 쓰기 좋다.
- **한계(검색 결과에서 지적)**: 근거가 정말 단순할 때만 적합하고, 감사나 설계 리뷰에는 너무 얇다. 선택지별 장단점이 중요하면 [MADR](#madr)로 간다. 
- **주의**: 어떤 글이 제시하는 "PR 논의 오버헤드 40% 감소" 같은 수치는 검증되지 않아 믿지 않는다.

## 그림으로 보기
```mermaid
flowchart LR
    C["맥락"] --> F["걱정거리"]
    F --> D["결정한 옵션"]
    D --> Q["달성할 품질"]
    D --> X["감수하는 단점"]
    D -.긴 형식.-> N["버린 대안 + because"]
```

## 예시
In the context of 주문 이벤트 저장, facing 팀이 Kafka 운영 경험이 없다는 점, we decided for PostgreSQL to achieve 낮은 운영 부담, accepting 이벤트 처리량의 상한.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| Y-Statement | 한 문장 요약 |
| [MADR](#madr) | 옵션별 장단점을 다 적는 구조 |
| Nygard ADR | 제목·상태·맥락·결정·결과 5항목 |
| [결정 로그](#decision-log) | 이 기록들의 모음 |

## 더 읽을거리
- [ADR 개요 (adr.github.io)](https://adr.github.io/) — Y-Statement와 결정 로그 설명(열어서 읽음)
- [ADR Templates](https://adr.github.io/adr-templates/) — 템플릿 문장(열어서 읽음)
