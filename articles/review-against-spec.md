# 스펙 대조 리뷰

> 코드를 "아무 버그나 찾아라"로 리뷰하지 않고, **미리 써 둔 SPEC.md의 요구사항과 엣지 케이스가 구현·테스트됐는지**를 기준으로 diff를 검토하는 방식이다.

## 쉽게 말하면
건물 검수를 "이상한 데 없나요?"로 하지 않고 설계도 체크리스트(문 3개, 비상구 2개)와 대조해 하나씩 확인하는 것이다. 빠진 항목이 바로 드러난다.

## 자세히
(출처: Claude Code 공식 "Best practices"의 "Review against your spec"와 SPEC.md 작성 절, 2026-12-04 열어 확인.)
- **언제 쓰나(문서)**: 일반적인 버그 사냥보다 **계획 대비 검토**를 원할 때 리뷰 프롬프트를 직접 쓴다.
- **문서의 프롬프트 예**: `use a subagent to review the rate limiter diff against SPEC.md, check every requirement is implemented and the listed edge cases have tests, report gaps that affect correctness and skip style`.
- **구성**: ① 기준 문서(SPEC.md) ② 확인 항목(요구사항 구현, 엣지 케이스 테스트) ③ 보고 범위(정확성에 영향 주는 공백만) ④ 제외(스타일).
- **SPEC.md 흐름(문서)**: 스펙을 만든 뒤 **새 세션**에서 구현을 시작해 깨끗한 문맥과 서면 완료 정의를 갖게 하고, 같은 파일을 나중에 리뷰어에게 가리킨다.
- **독립성**: 리뷰는 구현 과정을 보지 않은 서브에이전트나 다른 세션이 맡아야 구현 추론에 휘둘리지 않는다.
- **한계(해석)**: 스펙이 틀렸거나 빈약하면 리뷰도 그 한계를 물려받는다. 스펙에 없는 버그는 일반 리뷰로 보완한다.

## 그림으로 보기
```mermaid
flowchart LR
  S["SPEC.md"] --> B["구현"]
  S --> R["리뷰어"]
  B --> D["diff"]
  D --> R
  R --> G["공백 목록"]
```
```mermaid
flowchart TD
  Q["요구사항 1개"] --> I{"구현됨?"}
  I -->|"아니오"| G1["공백 보고"]
  I -->|"예"| T{"테스트 있음?"}
  T -->|"아니오"| G2["테스트 공백 보고"]
  T -->|"예"| OK["통과"]
```

## 예시
```
rate limiter diff를 SPEC.md와 대조해 리뷰해.
모든 요구사항이 구현됐는지, 나열된 엣지 케이스에 테스트가 있는지 확인하고,
정확성에 영향 주는 공백만 보고해. 스타일은 제외.
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 스펙 대조 리뷰 | 기준 문서와 대조 |
| 일반 `/code-review` | 정확성 버그 전반 탐색 |
| [구조화된 리뷰 항목](#structured-review-rubric) | 출력 형식 |
| [skip style 지시](#skip-style-instruction) | 범위를 좁히는 문구 |

## 더 읽을거리
- [Best practices for Claude Code](https://code.claude.com/docs/en/best-practices) — 스펙 대비 리뷰 프롬프트(열어 확인).
