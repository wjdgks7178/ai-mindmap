# 질의는 끝에

> 긴 자료(문서)는 프롬프트 **위쪽**에, 질문·지시는 **맨 아래**에 두는 배치 규칙. Anthropic 문서는 20K 토큰 이상 입력에서 이 배치를 권한다.

## 쉽게 말하면
시험지에서 긴 지문을 먼저 읽고 마지막에 문제를 보는 구성이다. 질문이 지문 맨 앞에 있으면, 모델이 긴 자료를 읽는 동안 "무엇을 찾아야 하는지"가 멀어진다. 질문을 마지막에 다시 보게 하면 방금 읽은 자료와 바로 연결된다.

## 자세히
Anthropic *Prompting best practices*(platform.claude.com, 2026-12 열람)의 "Long context prompting" 절:
- 20K 토큰 이상 입력일 때, **긴 문서·데이터를 프롬프트 위쪽**, 즉 질의·지시·예시보다 앞에 둔다. 모든 모델에서 성능이 좋아진다고 쓴다.
- 주석: **질의를 끝에 두면 응답 품질이 최대 30% 개선될 수 있다**(테스트 기준, 특히 복잡한 다중 문서 입력). 이 수치는 Anthropic 자체 테스트 주장이며 조건은 공개되지 않았다.
- 다중 문서는 `<document index="1"><source>…</source><document_content>…</document_content></document>` 식으로 [XML 태그](#xml-document-structure)로 감싼다.
- 문서 없이 지시만 길면 해당 없음. 지시·형식 요구가 길 때는 질의 뒤에 짧은 요약 지시를 한 번 더 두는 방법을 쓰기도 한다(제안).
- 위치 실험으로 확인: 내 모델·내 과제에서 위/아래 배치를 바꿔 정답률을 비교한다([위치 실험](#context-position-experiment)).

## 그림으로 보기
```mermaid
flowchart TD
  D["긴 문서들<br/>XML 태그로 구분"] --> Q["질문·지시<br/>맨 아래"]
  Q --> A["답변"]
```
```mermaid
flowchart LR
  B1["질문 → 문서"] -->|"약함"| R1["질문이 멀어짐"]
  B2["문서 → 질문"] -->|"권장"| R2["질문이 가까움"]
```

## 예시
```
<documents>
  <document index="1"><source>계약서A.pdf</source><document_content>…</document_content></document>
  <document index="2"><source>계약서B.pdf</source><document_content>…</document_content></document>
</documents>

위 두 계약서에서 해지 조건의 차이를 표로 정리해 줘.
```
- 사내 규정 챗봇에서 검색된 문서를 위에, 사용자 질문은 맨 아래에 붙이는 템플릿.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 질의는 끝에 | 문서→질문 순서 |
| [중간 정보 소실](#lost-in-the-middle) | 중간 위치의 정보가 약해지는 현상 |
| 시스템 프롬프트 | 역할·규칙. 문서 배치와는 별개 층 |
| [XML 문서 구조화](#xml-document-structure) | 문서를 태그로 감싸는 방법(짝) |

## 더 읽을거리
- [Prompting best practices — Long context prompting (Anthropic)](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) — 위치·XML 권고.
