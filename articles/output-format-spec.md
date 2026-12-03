# 출력 형식 명세

> 서브에이전트(또는 모델)에게 **결과를 어떤 구조로 돌려줄지 미리 정해 주는 것**이다. 형식이 정해져 있어야 리드 에이전트나 사람이 여러 결과를 합치고 검증하기 쉽다.

## 쉽게 말하면
여러 지점 매니저에게 "보고해 주세요"라고만 하면 어떤 이는 이메일, 어떤 이는 구두로 한다. "매출·재고·이슈 3줄, 숫자는 표"라고 양식을 주면 본사가 한 장으로 합친다.

## 자세히
(출처: Anthropic Engineering "How we built our multi-agent research system"의 위임 원칙, "Building effective agents" 부록. 2026-12-03 확인. 구체 양식은 일반론.)
- **원칙(글)**: 서브에이전트에게 목표·**출력 형식**·도구/출처 안내·작업 경계를 준다. 짧고 모호한 지시는 낭비를 낳았다.
- **형식에 넣을 것(요령)**
  1. **구조**: JSON 스키마, 표 열 이름, 섹션 제목.
  2. **근거 표기**: 주장마다 출처 URL·날짜를 붙이게 한다(검증 가능성).
  3. **길이 제한**: "요약 5문장 이내", "항목당 200자".
  4. **불확실성 표기**: "확인 못 한 것은 '미확인'으로 표시".
  5. **없음 처리**: 결과가 없을 때의 값(빈 배열, "해당 없음").
- **합치기 쉬움**: 모든 서브에이전트가 같은 형식을 쓰면 리드는 자동 병합·중복 제거·모순 탐지를 할 수 있다. 큰 결과는 컨텍스트에 직접 싣지 말고 파일로 저장하고 경로만 돌려주게 하는 방식도 쓴다(일반론).
- **모델 친화적 형식**: "Building effective agents" 부록은 모델이 인터넷 텍스트에서 자연스럽게 보던 형식에 가깝게 하라고 권한다(포맷이 낯설면 오류가 늘 수 있음).
- **검증**: 형식은 [구조화 출력 검증](#structured-output-validation)으로 코드가 확인한다.

## 그림으로 보기
```mermaid
flowchart LR
  S1["서브A 결과: 같은 양식"] --> M["리드: 병합·중복 제거"]
  S2["서브B 결과: 같은 양식"] --> M
  S3["서브C 결과: 같은 양식"] --> M
  M --> R["최종 보고"]
```
```mermaid
flowchart TD
  F["출력 형식 명세"] --> F1["구조·스키마"]
  F --> F2["근거 URL·날짜"]
  F --> F3["길이 제한"]
  F --> F4["미확인 표시"]
```

## 예시
```
출력(JSON):
{"findings":[{"claim":"...","source_url":"...","date":"YYYY-MM-DD","confidence":"high|medium|low"}],
 "not_found":["확인하지 못한 항목"]}
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 출력 형식 명세 | 결과의 모양을 지정 |
| [작업 경계](#task-boundary) | 일의 범위를 지정 |
| [구조화 출력 검증](#structured-output-validation) | 지정한 형식을 코드로 확인 |
| JSON 모드 | API 수준에서 JSON을 강제하는 기능 |
| [위임 프롬프트](#delegation-prompt) | 형식은 그 구성 요소 |

## 더 읽을거리
- [How we built our multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system) — 서브에이전트에 줄 지시 요소(열어서 확인).
- [Building effective agents](https://www.anthropic.com/research/building-effective-agents) — 부록 2의 출력 형식 권고(열어서 확인).
