# 원칙에 좋은/나쁜 예 붙이기

> 에이전트에게 주는 **규칙·원칙 문서에는 추상적 문장만 쓰지 말고 "이렇게 하라(좋은 예) / 이렇게 하지 마라(나쁜 예)" 코드나 사례를 함께** 붙이는 작성 요령이다.

## 쉽게 말하면
"단정하게 입으세요"라는 규정은 사람마다 다르게 읽는다. 사진 두 장(OK 복장 / NG 복장)을 붙이면 모두가 같은 그림을 본다. 에이전트도 마찬가지로 예시를 보고 패턴을 따른다.

## 자세히
(Anthropic Claude 프롬프트 모범 사례 문서의 "Use examples effectively" 절 확인, OpenAI "Harness engineering"의 황금 원칙 맥락)
- **예시의 힘**(Anthropic 문서): 예시는 출력 형식·어조·구조를 조정하는 가장 믿을 만한 방법 중 하나이며, 잘 만든 몇 개(few-shot)가 **정확도와 일관성**을 높인다.
- **좋은 예시의 조건**(같은 문서)
  - **Relevant**: 실제 사용 사례와 비슷할 것.
  - **Diverse**: 경계 사례를 포함하고 의도치 않은 패턴을 배우지 않도록 충분히 다양할 것.
  - **Structured**: `<example>` 태그(여럿이면 `<examples>`)로 감싸 지시와 구분.
  - 권장 개수: **3~5개**. Claude에게 예시의 관련성·다양성을 평가시키거나 추가 예시를 만들게 할 수도 있다.
- **원칙 문서에 적용**: OpenAI 글은 "황금 원칙"을 저장소에 인코딩하고 위반을 스캔·정리한다고 설명한다(원칙의 형식은 글에 없음). 원칙 한 줄에 **이유**, **나쁜 예**, **좋은 예**, **자동 검사 방법**을 붙이면 에이전트가 해석 차이 없이 따르고 린트로 승격하기 쉽다. → [황금 원칙](#golden-principles), [리뷰 지적을 린트로](#lint-rule-from-review)
- **주의**: 예시가 하나뿐이면 그대로 베낄 위험이 있다 → 서로 다른 상황 2~3개와 "예시는 모양일 뿐"이라는 한 줄. 예시와 규칙이 충돌하지 않게 함께 유지(낡은 예시는 [의미상 문서 낡음](#semantic-doc-drift)의 한 형태).

## 그림으로 보기
```mermaid
flowchart TD
  P["원칙 한 줄"] --> W["이유"]
  P --> B["나쁜 예"]
  P --> G["좋은 예"]
  P --> C["자동 검사 방법"]
```
```mermaid
flowchart LR
  A["추상 원칙만"] --> X["해석이 갈림"]
  B["원칙 + 3~5개 다양한 예"] --> Y["일관된 결과"]
```

## 예시
```markdown
## 원칙: 외부 입력은 경계에서 검증한다
이유: 내부 코드가 검증된 형태만 받게 하려고.
❌ 나쁜 예
  const age = req.body.age + 1   // 문자열일 수 있음
✅ 좋은 예
  const { age } = AgeSchema.parse(req.body); const next = age + 1
검사: lint/no-unvalidated-body (docs/lint.md)
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 원칙 + 예시 | 해석 차이를 줄임 |
| 원칙만 | 짧지만 모호 |
| 예시만 | 복제 위험, 이유 모름 |
| [황금 원칙](#golden-principles) | 상위 개념 |

## 더 읽을거리
- [Prompting best practices — Use examples effectively (Claude Docs)](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) — 예시의 조건과 개수.
- [Harness engineering (OpenAI)](https://openai.com/index/harness-engineering/) — 황금 원칙의 코드화.
