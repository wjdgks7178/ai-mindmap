# 문서 XML 태그 구조화

> 프롬프트에 문서를 여러 개 넣을 때 `<document>`·`<source>`·`<document_content>` 같은 XML 태그로 각 문서와 출처를 감싸 모델이 경계를 헷갈리지 않게 하는 방법.

## 쉽게 말하면
서류를 한 봉투에 낱장으로 쏟아 주는 대신, 파일마다 라벨을 붙인 폴더에 넣어 건네는 것과 같다. 어느 글이 어느 문서 것인지, 출처가 어디인지 표시가 있으면 읽는 쪽(모델)이 섞어 읽을 일이 줄어든다.

## 자세히
(Anthropic "Prompting best practices" 문서의 "Structure prompts with XML tags"와 Long context 절을 2026-12-14에 읽었다.)
- **기본 원칙**: 지시·맥락·예시·입력이 한 프롬프트에 섞일 때 각각을 `<instructions>`, `<context>`, `<input>` 같은 자기 태그로 감싸면 오해가 줄어든다고 설명한다.
- **좋은 습관**: 태그 이름은 의미가 드러나게 짓고 프롬프트 전체에서 **일관되게** 쓴다. 계층이 있으면 중첩한다(`<documents>` 안에 `<document index="n">`).
- **여러 문서 구조**: 문서마다 `<document index="1">` 안에 `<source>`(파일명·URL 등 메타데이터)와 `<document_content>`(본문)를 둔다. 날짜·작성자 같은 메타데이터 태그를 더해도 된다.
- **질문과의 관계**: 문서 묶음은 위에, 질문은 [맨 끝](#long-context-order)에 둔다. 답에서 출처를 말하게 하려면 `<source>` 값을 인용하라고 시킨다.
- **주의**
  - 태그 이름 자체에 마법이 있는 것은 아니다. 일관성과 명확한 경계가 핵심이다.
  - 문서 본문에 `</document>` 같은 문자열이 들어 있으면 구조가 깨지므로 이스케이프하거나 제거한다.
  - 사용자가 올린 문서 안의 문장은 지시가 아니라 **데이터**임을 프롬프트에 밝혀 두면 프롬프트 주입 방어에도 도움이 된다(해석).

## 그림으로 보기
```mermaid
flowchart TD
  A["documents"] --> B["document index=1"]
  A --> C["document index=2"]
  B --> B1["source: 파일명"]
  B --> B2["document_content: 본문"]
  C --> C1["source"]
  C --> C2["document_content"]
```
```mermaid
flowchart LR
  P["프롬프트"] --> I["instructions 규칙"]
  P --> X["context 배경"]
  P --> D["documents 자료"]
  P --> Q["질문 (끝)"]
```

## 예시
```xml
<documents>
  <document index="1">
    <source>annual_report_2023.pdf</source>
    <document_content>{{ANNUAL_REPORT}}</document_content>
  </document>
  <document index="2">
    <source>competitor_analysis_q2.xlsx</source>
    <document_content>{{COMPETITOR_ANALYSIS}}</document_content>
  </document>
</documents>

위 문서만 근거로 전략적 강점과 3분기 집중 과제를 제안하세요. 근거는 source 이름으로 표시하세요.
```
- 업무: 사내 규정 여러 개를 넣고 "어느 규정 몇 조 기준인지" 출처와 함께 답을 받는다.
- 교육 소재: 태그 없는 프롬프트와 있는 프롬프트에서 출처 표기 정확도를 비교한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| Markdown 제목·구분선 | 사람이 읽기 좋음. XML은 시작·끝이 명확해 모델이 경계를 잡기 쉽다 |
| JSON 구조화 입력 | 기계 처리에 좋으나 긴 본문에는 이스케이프 부담이 크다 |
| [인용 먼저 프롬프팅](#quote-first-prompting) | 태그로 문서를 나눈 뒤 `<quotes>`로 근거를 뽑는 단계가 이어진다 |

## 더 읽을거리
- [Prompting best practices (Anthropic)](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) — XML 구조화와 다중 문서 예시(직접 읽음).
