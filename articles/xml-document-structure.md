# XML 태그 문서 구조화

> 긴 입력에 여러 문서를 넣을 때 **각 문서와 출처를 XML 태그로 감싸** 구분하는 방법. 모델이 어디서 어디까지가 어떤 문서인지 혼동하지 않게 한다.

## 쉽게 말하면
서류 뭉치를 클립이나 폴더 없이 한 더미로 주면 헷갈린다. 문서마다 폴더 라벨(`<document>`)을 붙여 주면 찾기도 인용하기도 쉽다.

## 자세히
Anthropic 프롬프트 가이드 요약(검색 결과)을 확인했다.
- **긴 자료는 위쪽에**: 긴 문서·입력을 프롬프트 **상단**(질의·지시·예시 위)에 두면 모든 모델에서 성능이 좋아진다고 안내한다. 질의를 **끝**에 두면 복잡한 다중 문서 입력에서 품질이 높아진다고 한 예전 문서에는 "최대 30%"라는 시험 수치가 있었으나 **역사적 수치**로 보는 것이 안전하다.
- **XML 태그**: 각 종류의 내용을 `<instructions>`, `<context>`, `<input>` 같은 태그로 감싸면 오해가 줄어든다. 여러 문서는 `<document>` 안에 `<source>`와 `<document_content>`를 두는 구조가 소개되어 왔다(구체 태그 이름은 예시이며 문서 최신판 확인).
- **먼저 인용**: 긴 문서에서는 모델에게 관련 부분을 먼저 인용하게 하면 나머지 "소음"을 걸러 내는 데 도움이 된다.
- 연구 맥락: 정보가 중간에 있으면 성능이 떨어진다는 연구([중간 정보 소실](#lost-in-the-middle))가 있으므로, 구조화는 위치 문제를 **완화하는 보조 수단**이다(해결책 그 자체는 아님).
- 동일 태그명을 일관되게 쓰고, 참조할 때 태그 이름으로 가리킨다("`<document>`의 source가 A인 것").

## 그림으로 보기
```mermaid
flowchart TD
  P["프롬프트"] --> D1["<document> source=A <br/>내용"]
  P --> D2["<document> source=B <br/>내용"]
  P --> Q["질의·지시는 끝에"]
```
```mermaid
flowchart LR
  A["문서 더미"] -->|"태그로 구분"| B["출처 인용 쉬움"]
```

## 예시
```xml
<documents>
  <document index="1"><source>정책_2026.pdf</source>
    <document_content>...</document_content></document>
  <document index="2">...</document>
</documents>
질문: 위 문서에서 환불 기한을 먼저 인용하고 답하세요.
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| XML 태그 구조화 | 문서 경계와 출처를 명시 |
| 위치 재배치 | 중요 문서를 앞·끝으로 이동 |
| [XML 태그 프롬프팅](#xml-tag-prompting) | 지시·데이터 분리의 일반 기법 |
| [중간 정보 소실](#lost-in-the-middle) | 상위 노드 |

## 더 읽을거리
- [Prompting best practices: long context (Anthropic)](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/long-context-tips) — 긴 자료 배치와 태그.
- [Lost in the Middle](https://arxiv.org/abs/2307.03172) — 위치 문제 연구.
