# 긴 자료는 위에 질문은 끝에

> 프롬프트에 긴 문서를 넣을 때 **문서를 앞쪽(지시·예시보다 위)에, 질문은 맨 끝에** 두라는 배치 규칙. Anthropic은 끝에 질문을 두면 복잡한 다중 문서 입력에서 응답 품질이 최대 30% 좋아질 수 있다고 안내한다.

## 쉽게 말하면
시험지를 받을 때 지문을 먼저 읽고 마지막에 문제를 보는 것과 같다. 문제를 먼저 보면 지문을 읽는 내내 문제를 붙들고 있어야 하지만, 지문을 다 읽은 뒤 문제가 나오면 방금 읽은 내용 위에서 곧바로 답할 수 있다. 모델도 프롬프트의 마지막 부분을 가장 가까이 두고 답을 시작한다.

## 자세히
(Anthropic "Prompting best practices" 문서의 Long context prompting 절을 2026-12-14에 읽었다.)
- **긴 데이터는 위에**: 긴 문서·입력을 프롬프트 앞쪽, 질문·지시·예시보다 위에 둔다. 문서는 모든 모델에서 성능이 좋아진다고 설명한다.
- **질문은 끝에**: 질문을 끝에 두면 테스트에서 응답 품질이 **최대 30%** 개선될 수 있다. 특히 문서가 여러 개인 복잡한 입력에서 그렇다. 이 수치는 Anthropic의 내부 테스트 주장이고 과제마다 다르다.
- **구조화**: 문서가 여러 개면 `<document>` 안에 `<source>`와 `<document_content>` 태그를 넣어 구분한다([문서 XML 태그 구조화](#xml-tags-for-documents)).
- **왜 효과가 있나(해석)**: [중간 소실](#lost-in-the-middle) 연구처럼 모델은 긴 입력의 시작과 끝에 더 잘 주목한다. 질문을 끝에 두면 질문이 "가장 최근 맥락"이 된다. 정확한 내부 원리는 문서에 없으므로 추정이다.
- **예외**: 문서가 짧으면 차이가 작다. 시스템 프롬프트의 역할·규칙처럼 짧고 항상 적용되는 지시는 앞에 두어도 된다.

## 그림으로 보기
```mermaid
flowchart TD
  A["① 긴 문서들<br/>document 태그"] --> B["② 지시·출력 형식·예시"]
  B --> C["③ 질문 (맨 끝)"]
  C --> D["응답"]
```
```mermaid
flowchart LR
  X["나쁜 순서<br/>질문 → 문서"] -. "긴 문서에 질문이 묻힘" .-> Y["품질 저하 가능"]
  Z["좋은 순서<br/>문서 → 질문"] --> W["질문이 최근 맥락"]
```

## 예시
```xml
<documents>
  <document index="1"><source>2025_매출.pdf</source>
    <document_content>{{SALES_2025}}</document_content></document>
  <document index="2"><source>2026_매출.pdf</source>
    <document_content>{{SALES_2026}}</document_content></document>
</documents>

두 해의 매출 보고서를 비교해 증가율이 가장 큰 사업부를 알려 주세요.
```
- 업무: 계약서 3건 비교, 회의록 여러 개 요약처럼 자료가 여러 개일 때 항상 "자료 → 질문" 순서로 템플릿화한다.
- 교육 소재: 같은 자료로 질문을 앞/뒤에 둔 두 프롬프트를 돌려 답을 비교해 보게 한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [인용 먼저 프롬프팅](#quote-first-prompting) | 순서가 아니라 "근거 문장을 먼저 뽑게" 하는 기법. 둘은 함께 쓴다 |
| [중간 소실](#lost-in-the-middle) | 긴 입력 가운데 정보를 놓치는 현상. 배치 규칙은 그 대응책 중 하나 |
| [RAG](#rag) | 필요한 조각만 검색해 넣어 길이를 줄임 |

## 더 읽을거리
- [Prompting best practices (Anthropic)](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) — 긴 문서 배치와 30% 설명(직접 읽음).
