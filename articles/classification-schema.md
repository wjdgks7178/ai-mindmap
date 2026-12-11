# 분류용 스키마 설계

> LLM에게 분류를 시킬 때 결과를 **카테고리·하위 카테고리·확신도·태그 같은 필드로 정해 받는** 스키마 설계. 라벨 정의가 명확할수록 정확해지고, 스키마는 그 정의를 코드로 못 박는 도구다.

## 쉽게 말하면
우체국 분류함에 "서울/부산/기타"처럼 칸이 분명하면 직원이 헷갈리지 않는다. 칸 이름이 모호하거나 "기타"에 모든 것이 쏟아지면 분류는 엉망이 된다. 스키마는 그 분류함의 칸 이름표이고, 좋은 분류는 좋은 칸 설계에서 시작한다.

## 자세히
(Anthropic 공식 Ticket routing 가이드 기준)
- **카테고리 정의가 핵심**: 가이드는 "Claude의 라우팅 능력은 시스템의 카테고리가 얼마나 잘 정의되었는가에 **정비례**한다"고 한다. 예: 기술 문제(하드웨어·소프트웨어 버그·호환성·성능), 계정 관리(비밀번호·접근·결제 문의·구독 변경), 제품 정보(기능 문의 등).
- **스키마 필드 제안**: `category`(enum), `subcategory`, `urgency`(enum), `confidence`(0~1), `needs_human`(bool), `tags`(리스트), 짧은 `rationale`. enum으로 못 박되, **대소문자 불일치**는 비교 시 방어([거절·잘림 처리](#extraction-refusal-handling)). 모델의 긴 추론 필드는 거절을 부를 수 있어 짧은 설명만 둔다(구조화 출력 문서).
- **성공 기준 예(가이드)**: 분류 일관성 95% 이상, 새 카테고리 적응(50~100개 샘플로 90% 이상), 다국어 정확도 하락 5~10% 이내.
- **20개 이상 카테고리면 계층화**: 클래스가 늘수록 필요한 예시가 늘어 프롬프트가 비대해진다. 분류 트리를 만들어 상위 분류기 → 하위 분류기로 연쇄 라우팅한다. 장점은 경로별 프롬프트로 정확도·섬세함이 오르는 것, 단점은 지연 증가(가이드는 가장 빠른 모델 사용을 권함).
- **변동 큰 티켓**: 벡터 DB로 유사 예시를 검색해 프롬프트에 넣는 방법이 정확도를 71%에서 93%로 올렸다고 소개(분류 레시피 인용, 데이터셋에 따라 다름).
- **엣지 케이스 지침**: 간접 요청("2주째 택배가 안 와요"=주문 상태 문의), 감정이 의도를 가리는 경우("감정은 무시하고 요청 의도만 분석"), 한 티켓에 여러 이슈(주 의도 우선순위 명시).
- 평가: 클래스별 정확도·혼동 행렬을 보고 헷갈리는 쌍은 정의 문장을 다듬는다.

## 그림으로 보기
```mermaid
flowchart TB
    T["티켓"] --> L1["상위 분류기"]
    L1 --> A["기술 문제"]
    L1 --> B["결제 문의"]
    L1 --> C["일반 문의"]
    A --> A1["소프트웨어 설치"]
    A --> A2["하드웨어 진단"]
    B --> B1["환불 요청"]
    B --> B2["청구서 확인"]
```

## 예시
```python
class Ticket(BaseModel):
    category: Literal["technical","billing","general"]
    subcategory: str
    urgency: Literal["low","medium","high"]
    confidence: float
    needs_human: bool
    tags: list[str]
```
사내 헬프데스크 문의를 이 스키마로 받아, `needs_human`이 true이거나 confidence가 낮은 건만 담당자에게 보낸다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 분류 스키마 | 라벨·필드 정의를 코드로 고정 |
| [추출 스키마](#structured-output-extraction) | 문서에서 값을 뽑는 구조 |
| 계층 분류 | 카테고리가 많을 때 단계별로 나눔 |
| [성공 기준](#success-criteria-before-prompting) | 분류 품질 목표 정하기 |

## 더 읽을거리
- [Anthropic: Ticket routing](https://platform.claude.com/docs/en/about-claude/use-case-guides/ticket-routing) — 카테고리 정의·계층·엣지 케이스(열어서 읽음)
- [Anthropic: Structured outputs](https://platform.claude.com/docs/en/build-with-claude/structured-outputs) — enum·스키마 제약
