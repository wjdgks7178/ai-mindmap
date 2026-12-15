# 구조 테스트

> **구조 테스트**는 기능이 아니라 **코드의 구조 규칙**(층 간 의존 방향, 금지된 import, 파일 크기 등)이 지켜지는지를 자동으로 검사하는 테스트다. 에이전트가 만든 코드가 설계를 어기면 바로 실패한다.

## 쉽게 말하면
건축 심사에서 "기둥 간격이 규정에 맞는가"를 보는 것과 같다. 방이 예쁜지가 아니라 **뼈대가 규정을 지켰는지**를 기계가 재서 통과·불합격을 낸다.

## 자세히
(OpenAI "Harness engineering" 확인; 구현 예시는 일반 지식)
- 글에서 규칙은 **커스텀 린터와 구조 테스트**로 강제된다. 린터는 Codex가 생성했다고 한다. 목적은 "경계는 중앙에서 강제하고 경계 안에서는 국소적 자율"을 허용하는 것.
- **무엇을 검사하나**(글이 언급한 기계적 강제 항목): 층 간 의존 방향(`Types → Config → Repo → Service → Runtime → UI`), 횡단 관심사의 Providers 단일 경로, **구조화 로깅**, 스키마·타입 **이름 규칙**, **파일 크기 제한**, 플랫폼별 신뢰성 요건.
- **철학**: 글은 "구현이 아니라 **불변식(invariant)**을 강제"한다고 말한다. 출력이 사람의 스타일 취향과 다를 수 있지만 올바르고 유지보수 가능하며 **이후 에이전트 실행이 읽기 쉬우면** 괜찮다. 문서가 부족하면 규칙을 **코드로 승격**한다("When documentation falls short, we promote the rule into code").
- **구현 방식 예**(일반 지식): import 그래프를 파싱해 금지 방향의 간선이 있으면 실패하는 테스트, ESLint `no-restricted-imports`, Python `import-linter` 같은 도구, 파일 줄 수 검사 스크립트.
- **에이전트와 잘 맞는 이유**: 사람 리뷰는 느리고 놓치지만 테스트는 매번 같은 기준으로 돌고, 실패 메시지에 고치는 법을 넣으면 에이전트가 스스로 수정한다. → [린트 수정 안내 메시지](#lint-remediation-message)

## 그림으로 보기
```mermaid
flowchart LR
  A["에이전트가 코드 생성"] --> T["구조 테스트·린터 실행"]
  T -->|"통과"| M["병합"]
  T -->|"실패 + 수정 안내"| A
```
```mermaid
flowchart TD
  R["구조 규칙"] --> R1["층 간 의존 방향"]
  R --> R2["Providers 단일 경로"]
  R --> R3["파일 크기·이름 규칙"]
  R --> R4["구조화 로깅"]
```

## 예시
```python
# tests/test_architecture.py (개념 예시)
def test_ui_does_not_import_repo():
    violations = find_imports(src="app/ui", forbidden="app/repo")
    assert not violations, (
        f"UI 층이 Repo를 직접 import함: {violations}. "
        "Service 층을 통해 접근하세요. 규칙: docs/architecture.md#layers"
    )
```
- 실패 메시지에 **규칙·이유·수정 방법·링크**를 넣어 에이전트가 바로 고치게 한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 구조 테스트 | 코드 **구조** 규칙 검사 |
| 단위·통합 테스트 | **동작** 검사 |
| 린터 | 문법·스타일 규칙(구조 규칙도 가능) |
| [Providers 인터페이스](#providers-interface) | 구조 테스트가 지키는 설계 |
| [계층 아키텍처 불변식](#layered-architecture-invariant) | 검사 대상 규칙 |

## 더 읽을거리
- [Harness engineering (OpenAI)](https://openai.com/index/harness-engineering/) — 기계적 강제와 불변식.
