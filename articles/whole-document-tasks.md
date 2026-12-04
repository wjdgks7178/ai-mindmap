# 전체 종합형 과제

> 요약·모순 탐지·전체 구조 파악처럼 문서의 일부가 아니라 전체를 봐야 하는 과제. 관련 조각만 골라 넣는 방식이 맞지 않아, 긴 입력을 잘 다루는 프롬프트 구조(문서 위·질문 아래·인용 먼저)와 단계 분할이 필요하다.

## 쉽게 말하면
"이 책에서 3장의 결론만 알려 줘"는 사서가 3장만 뽑아 주면 된다. 하지만 "이 책 전체의 논리에 모순이 있나?"는 책 전체를 읽어야 한다. 이때는 조각 선별 대신, 큰 입력을 질서 있게 넣고 단계적으로 읽게 해야 한다.

## 자세히
(출처: Anthropic 프롬프팅 모범 사례의 "Long context prompting" 절, Contextual Retrieval 글을 열어 확인, 2026-12-04. 수치는 문서의 보고치다.)
- **선별이 안 맞는 경우**: 요약, 문서 간 모순·누락 탐지, 문서 전체의 주제·구조 분석, 여러 문서의 비교. 어떤 조각이 관련 있는지 미리 알 수 없다.
- **작은 지식 베이스는 통째로**: 약 20만 토큰(약 500쪽) 미만이면 전체를 프롬프트에 넣고 캐싱하라는 안내(Contextual Retrieval 글).
- **프롬프트 구조 지침(공식 가이드, 입력 2만 토큰 이상)**
  - 긴 자료를 프롬프트 **맨 위**, 질문·지시·예시는 아래에 둔다. 가이드는 질문을 끝에 두면 응답 품질이 최대 30% 향상될 수 있다고 한다(테스트 보고, 특히 복잡한 다중 문서).
  - 여러 문서는 `<document>`·`<source>`·`<document_content>` XML 태그로 구조화한다.
  - **인용 먼저**: 과제 전에 관련 부분을 먼저 인용(`<quotes>`)하게 해 관련 내용에 집중하고 나머지를 무시하게 한다.
- **단계 분할(제안)**: 문서를 구간별로 요약 → 요약들을 종합(맵-리듀스), 또는 서브에이전트가 각 문서를 읽고 요약만 메인에 반환해 메인 컨텍스트를 아낀다.
- **한계**: 긴 입력에서는 [방해 정보 효과](#distractor-effect)와 [섞은 건초더미 실험](#shuffled-haystack)이 보여 주듯 세부 정보가 묻힐 수 있어 중요한 숫자는 인용으로 확인시킨다.

## 그림으로 보기
```mermaid
flowchart TD
  T{"과제 유형"} -->|"특정 사실 찾기"| S["선별 후 투입"]
  T -->|"요약·모순 탐지·비교"| W["전체 투입 · 구조화"]
  W --> P["문서 위 · 질문 아래 · 인용 먼저"]
```
```mermaid
flowchart LR
  D["긴 문서"] --> P1["구간별 요약"]
  P1 --> P2["요약 종합"]
  P2 --> R["최종 답변 + 근거 인용"]
```

## 예시
```xml
<documents>
  <document index="1"><source>2026_policy.pdf</source><document_content>…</document_content></document>
  <document index="2"><source>2025_policy.pdf</source><document_content>…</document_content></document>
</documents>
두 정책 문서에서 서로 모순되는 조항을 찾아라. 먼저 관련 문장을 <quotes>에 인용한 뒤 모순을 설명하라.
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 전체 종합형 과제 | 전체를 봐야 하는 과제 |
| [프롬프트 전 컨텍스트 선별](#context-selection-before-prompt) | 일부만 필요한 과제에 적합 |
| [집중 프롬프트 vs 전체 투입](#focused-vs-full-prompt) | 두 방식의 비교 |
| [방해 정보 효과](#distractor-effect) | 긴 입력의 위험 |

## 더 읽을거리
- [Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) — Long context prompting(열어서 확인).
- [Contextual Retrieval (Anthropic)](https://www.anthropic.com/news/contextual-retrieval) — 20만 토큰 기준(열어서 확인).
