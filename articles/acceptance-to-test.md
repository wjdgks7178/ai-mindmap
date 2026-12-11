# 수용 기준에서 테스트로

> 수용 기준에서 테스트로 가는 흐름은 **"이러면 완료"라고 적은 수용 기준(시나리오·수치)을 자동으로 실행되는 테스트로 옮기는 과정**이다. 코드 기능은 pytest·behave 같은 테스트로, AI 기능은 평가(eval)로 바뀐다.

## 쉽게 말하면
시험 문제의 채점 기준표를 채점 기계에 입력하는 일과 같다. "10만 원 이상이면 10% 할인"이라는 문장이 기계가 읽는 시험 문제(입력 → 기대 출력)가 되면, 사람이 확인하지 않아도 매번 같은 기준으로 통과·실패가 가려진다.

## 자세히
(Cucumber BDD·Gherkin 문서, Anthropic "Define your success criteria" 직접 읽음. 변환 예는 behave·pytest-bdd·pytest로 직접 실행해 통과를 확인, 2026-12-11.)
- **전체 흐름**: ① 수용 기준을 **사례(Given/When/Then)나 수치 조건**으로 적는다([Gherkin](#gherkin), [측정 가능한 기준](#measurable-success-criteria)) ② 각 사례를 **먼저 실패하는 테스트**로 시스템에 연결한다(Cucumber 자동화 단계) ③ 구현해 통과시킨다 ④ CI에서 항상 실행한다.
- **코드 기능의 변환(직접 실행한 예)**
  - behave: `.feature` 파일 + 단계 정의 → `2 scenarios passed, 6 steps passed`.
  - pytest-bdd: 같은 `.feature`를 `scenarios("discount.feature")`로 읽어 `2 passed`.
  - 일반 pytest 매개변수화: `@pytest.mark.parametrize("total,expected", [(50000,50000),(100000,90000)])`로 같은 사례를 표로 표현하면 `2 passed`. **Gherkin 없이도** 수용 기준을 테스트로 옮길 수 있다. 팀이 비개발자와 문장 단위로 검토하려면 Gherkin, 개발자끼리라면 매개변수화 테스트가 가볍다.
- **AI 기능의 변환(Anthropic 문서의 표)**: 기준→평가 방법: 과제 충실도 = 라벨된 정답과 **정확 일치**, 일관성 = 패러프레이즈 질문 응답의 **임베딩 코사인 유사도**, 관련성·일관성 = 참조 요약 대비 **ROUGE-L**, 어조·스타일 = **LLM 리커트 1~5점 채점**, 개인정보 = **LLM 이진 분류**. 문서의 정확 일치 예: `model_output.strip().lower() == correct_answer.lower()`. 설계 원칙: 과제에 특화된 평가(극단 사례 포함), 가능하면 자동 채점, **손으로 채점한 소량보다 자동 채점된 대량**을 우선.
- **추적성(일반)**: 수용 기준 ↔ 테스트 이름을 일대일로 붙이고(`test_ac3_...`), 실패 시 어느 기준이 깨졌는지 바로 보이게 한다.
- **함정**: ① 테스트가 구현 세부(버튼 ID)에 묶여 쉽게 깨짐 → 행동 기준으로 ② 수치 기준에 맞는 시험 세트가 없음 ③ 한 번 통과하면 방치 → CI 상시 실행 ④ LLM 채점기 자체의 신뢰도 확인 필요.
- **AI 에이전트와**: 먼저 실패하는 테스트를 사람이 쓰고, 에이전트가 통과시키게 하면 "완료" 판정이 객관적이 된다.

## 그림으로 보기
```mermaid
flowchart LR
  A["수용 기준<br/>사례·수치"] --> T["테스트·평가 코드"]
  T --> F["처음엔 실패"]
  F --> I["구현"]
  I --> P["통과"]
  P --> C["CI에서 상시 실행"]
```
```mermaid
flowchart TD
  K["수용 기준 종류"] --> K1["규칙·계산: 정확 일치 테스트"]
  K --> K2["문장 품질: LLM 채점·ROUGE"]
  K --> K3["일관성: 임베딩 유사도"]
  K --> K4["안전·개인정보: 이진 분류"]
```

## 예시
- 기준 "10만 원 이상 10% 할인" → `parametrize` 테스트 `(100000, 90000)` 추가.
- 기준 "응답 톤이 공손해야 한다" → 샘플 100개를 LLM 리커트 채점 평균 4.0 이상으로 통과 판정.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 수용 테스트 | 수용 기준을 검증하는 테스트 |
| 단위 테스트 | 코드 조각 수준의 검증 |
| 평가(eval) | AI 출력 품질을 측정하는 테스트 묶음 |
| [BDD](#bdd) | 사례를 합의해 테스트로 연결하는 방식 |

## 더 읽을거리
- [Define your success criteria (Anthropic 문서)](https://platform.claude.com/docs/en/test-and-evaluate/define-success) — 기준→평가 방법 표, 직접 읽음.
- [Behaviour-Driven Development (Cucumber)](https://cucumber.io/docs/bdd/) — 실패하는 테스트로 시작하는 자동화, 직접 읽음.
