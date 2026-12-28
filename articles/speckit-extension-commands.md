# Spec Kit 확장 명령

> Spec Kit 본체를 부풀리지 않고 기능을 더하는 **확장(extension)** 체계. 대표 확장으로 버그를 평가·수정·검증하는 `bug`와 아이디어를 평가하는 `assess`가 있다.

## 쉽게 말하면
스마트폰의 기본 앱은 그대로 두고 필요한 앱만 설치하는 것과 같다. 기본 흐름(spec→plan→tasks)에 "버그 진료소"나 "아이디어 심사대"를 옵션으로 붙인다.

## 자세히
GitHub 문서(Agentic Bug Fix 페이지, 이슈 #5036)를 직접 읽었다.
- **설치**: `specify extension add <이름>`, URL 직접 설치는 `--from <url>`, 탐색은 `specify extension search`·`list`. 기본은 업스트림 카탈로그이며 조직 카탈로그는 `SPECKIT_CATALOG_URL`로 지정한다. 커뮤니티 확장은 저자가 관리하며 메인테이너가 코드를 검토·보증하지 않으니 설치 전에 소스를 본다. 확장은 `extension.yml` 매니페스트가 필요하다(내용 구조는 이번에 확인 못 함).
- **bug 확장**(`specify extension add bug`): 버그마다 `.specify/bugs/<slug>/` 폴더에 단계별 보고서 하나씩.
  - `/speckit.bug.assess`(읽기 전용, `assessment.md`): 보고된 것이 진짜 버그인지 판단하고 의심 코드 경로와 해결안을 제시.
  - `/speckit.bug.fix`(`fix.md`): 소스 코드를 고치는 **유일한** 단계. 평가에 적은 파일 안에서만 고치고 범위를 넓히면 "Deviations from Assessment"에 기록.
  - `/speckit.bug.test`(읽기 전용, `test.md`): 재현과 추가 테스트를 다시 돌려 `verified`·`partial`·`failed` 판정. 재현을 안 돌렸으면 `partial`로 강등.
  - 세 명령은 `slug=<이름>`(소문자 케밥)을 공유. 각 명령에 `before_bug_<명령>`·`after_bug_<명령>` 훅이 있다.
- **assess 확장**: 결과를 `.specify/assessments/<slug>/`에 쓰며 intake·research·define·shape·decide 단계를 거쳐 go·needs-clarification·kill 판정(검색 요약, 본문 미확인).
- **알려진 문제(이슈 #5036, bug 확장 v1.0.1)**: README의 점(.) 표기가 스킬 방식 통합(Claude Code·Codex)의 하이픈 이름과 달라 안 먹는다. 재평가 시 덮어쓰기 질문이 `assessment.md`만 다뤄 옛 `fix.md`·`test.md`가 남고, `test`가 새 평가와 옛 수정을 짝지어 검증할 수 있다(이슈 작성자가 소스를 읽고 지적, 실행 확인은 아님). 이슈는 stale 표시, 연결된 PR #5069가 열려 있다.

## 그림으로 보기
```mermaid
flowchart LR
  R["버그 보고·URL"] --> A["bug.assess<br/>읽기 전용"]
  A --> F["bug.fix<br/>코드 수정"]
  F --> T["bug.test<br/>verified·partial·failed"]
  A -.-> AM["assessment.md"]
  F -.-> FM["fix.md"]
  T -.-> TM["test.md"]
```

```mermaid
flowchart TB
  I["아이디어"] --> I1["intake"] --> I2["research"] --> I3["define"] --> I4["shape"] --> I5["decide"]
  I5 --> V["go · needs-clarification · kill"]
```

## 예시
```text
specify extension add bug
/speckit.bug.assess  slug=login-timeout   (보고서 붙여넣기)
/speckit.bug.fix     slug=login-timeout
/speckit.bug.test    slug=login-timeout
```
에이전트에 따라 `/speckit-bug-assess`처럼 하이픈으로 불러야 할 수 있다([명령 표기 차이](#speckit-command-naming)).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 코어 명령 | specify·plan·tasks·implement 등 기본 흐름 |
| bug 확장 | 이미 있는 코드의 버그 처리용, 옵션 설치 |
| assess 확장 | 아이디어의 가치 판단, 코드 수정 아님 |
| [clarify·analyze·checklist](#speckit-clarify-analyze-checklist) | 코어 보조 명령 |

## 더 읽을거리
- [Agentic Bug Fix (Spec Kit 문서)](https://github.github.com/spec-kit/reference/agentic-bugfix.html) — 직접 읽음.
- [이슈 #5036](https://github.com/github/spec-kit/issues/5036) — 직접 읽음.
- [spec-kit extensions 디렉터리](https://github.com/github/spec-kit/tree/main/extensions) — 직접 읽음(개요만).
