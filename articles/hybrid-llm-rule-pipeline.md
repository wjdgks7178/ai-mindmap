# LLM+규칙 하이브리드 파이프라인

> 문서에서 값을 읽어 내는 **추출은 LLM**이, 승인·거절 같은 **판정은 규칙 엔진**이 맡는 분업 구조. LLM의 유연함과 규칙의 일관성·감사 가능성을 함께 얻는다.

## 쉽게 말하면
접수 창구 직원(LLM)이 제각각인 서류를 읽어 표준 양식에 옮겨 적고, 심사 부서(규칙)는 그 양식만 보고 규정대로 판정한다. 직원이 양식을 잘못 채우면 심사 전에 형식 검사에서 걸러 낸다.

## 자세히
- **단계**: ① LLM이 비정형 입력(이메일·PDF)에서 필드를 추출 ② 스키마로 형식 검증 ③ 규칙 엔진([BRMS](#brms))이 판정 ④ 애매하거나 거부된 건은 사람 검토 ⑤ 모든 단계 기록([결정 감사 가능성](#decision-auditability)).
- **구조화 출력(Claude API 문서)**: 응답을 JSON 스키마에 맞추면 잘못된 JSON·필수 필드 누락·타입 불일치에 따른 재시도를 줄인다. 두 기능: JSON 출력(`output_config.format`)과 엄격한 도구 사용(`strict: true`). 예: 이메일에서 name·email·plan_interest·demo_requested를 추출하는 스키마. Pydantic과 함께 `client.messages.parse(...)`로 검증된 객체를 받는다.
- **지원 범위·제한**: object·array·string·integer·number·boolean·null, enum·const, anyOf, $ref 등 지원. 재귀 스키마, oneOf, not 미지원. 첫 요청은 문법 컴파일 지연이 있고 컴파일된 문법은 마지막 사용 후 24시간 캐시된다. 스키마 구조 변경은 캐시를 무효화한다. 형식 설명용 시스템 프롬프트 때문에 입력 토큰이 늘어난다. 해당 페이지가 잘려 거부(refusal)·max_tokens 절단 설명은 읽지 못했다(일반 원칙으로는 stop_reason을 확인해야 함).
- **스키마가 못 하는 것**: 형식이 맞아도 값이 틀릴 수 있다. 원문 대조·합계 검산 같은 의미 검사를 코드로 따로 둔다([LLM과 규칙 검증 결합](#llm-plus-rules-validation)).
- **분업 기준**(해석): 문장 이해·정규화는 LLM, 금액 한도·자격 요건 같은 정책 판정은 규칙. 정책이 자주 바뀌고 설명 책임이 있는 영역일수록 규칙 쪽 비중을 키운다.

## 그림으로 보기
```mermaid
flowchart LR
    D["서류·이메일"] --> L["LLM 추출"] --> V["스키마·원문 검증"] --> R["규칙 엔진 판정"] --> O["결과"]
    V -->|"실패·애매"| H["사람 검토"]
    R --> LOG["감사 로그"]
```

```mermaid
flowchart TD
    A["LLM: 유연·확률적"] --- B["규칙: 일관·설명 가능"]
    A --> C["추출·요약"]
    B --> D["판정·한도"]
```

## 예시
- 보험 청구: LLM이 진단서에서 진단명·금액을 추출하고 규칙이 약관 한도를 적용한다. 교육에서는 "LLM에게 맡길 일 / 규칙에 맡길 일" 분류표를 만든다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 하이브리드 파이프라인 | 추출 LLM + 판정 규칙의 분업 |
| LLM 단독 판정 | 유연하나 일관성·감사에 약함 |
| 규칙 단독 | 정형 입력만 가능 |
| [뉴로-심볼릭 AI](#neuro-symbolic-ai) | 이 구조의 이론적 상위 개념 |

## 더 읽을거리
- [Claude 구조화 출력 문서](https://platform.claude.com/docs/en/build-with-claude/structured-outputs) — JSON 스키마 강제, 지원 범위, 지연·캐시.
- [Business rules engine (Wikipedia)](https://en.wikipedia.org/wiki/Business_rules_engine) — 판정 쪽 규칙 엔진.
