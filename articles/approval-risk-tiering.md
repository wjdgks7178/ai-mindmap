# 위험도별 승인 기준

> 모든 도구에 사람 승인을 걸면 느리고 지치고, 하나도 안 걸면 위험하다. 그래서 **도구의 위험도에 따라 승인 수준을 나눠** 어디에 게이트를 둘지 정한다.

## 쉽게 말하면
회사 결재 규정과 같다. 사무용품 구매는 팀장 전결, 수백만 원 지출은 임원 결재, 서류 열람은 결재 없이 가능하게 나눠 둔다. 모든 것에 사장 도장을 요구하면 일이 멈춘다.

## 자세히
(출처: LangChain Deep Agents "Human-in-the-loop" 문서, 2026-12-04 열어 확인. LangGraph에 "무엇을 승인할지" 정해진 공식 목록은 없고 **위험 분류는 사용자가 정한다**는 것이 검색 결과의 결론이다.)
- **도구별 설정(문서)**: `interrupt_on`이 도구 이름을 `True`(승인·수정·거부·응답 모두 허용), `False`(중단 없음), 또는 `allowed_decisions` 목록으로 연결한다. 결정 종류는 approve, edit, reject, respond(respond는 "사용자에게 묻는" 도구용).
- **문서의 3단계 예**:
  - 높은 위험(`delete_file`): approve·edit·reject 전부 허용 — 전체 통제
  - 중간 위험(`write_file`): approve·reject만 — 인자를 못 고침
  - 낮은 위험(`read_file`): `False` — 중단 없음
- **위험 수준은 전용 API가 아니다**: 허용 결정 조합으로 표현한다. 서브에이전트는 자기 `interrupt_on`으로 상위 설정을 덮어쓸 수 있다.
- **분류 기준(해석)**: ① 되돌릴 수 있는가(삭제·결제·외부 발송은 어렵다) ② 외부 영향(고객·돈·법적 약속) ③ 데이터 민감도 ④ 실행 빈도(너무 잦으면 승인 피로). 한 블로그 예시는 LLM이 초안을 낮음·중간·높음으로 분류해 낮음만 자동 발송했다(비공식 사례).
- **승인 피로 주의**: 승인 요청이 너무 많으면 사람이 습관적으로 승인한다. 낮은 위험은 풀고 높은 위험에 집중한다.

## 그림으로 보기
```mermaid
flowchart TD
  T["도구 호출"] --> Q{"위험도"}
  Q -->|"낮음: 읽기"| A["바로 실행"]
  Q -->|"중간: 쓰기"| B["승인 또는 거부"]
  Q -->|"높음: 삭제·결제"| C["승인·수정·거부"]
```
```mermaid
flowchart LR
  R["분류 기준"] --> R1["되돌릴 수 있나"]
  R --> R2["외부 영향"]
  R --> R3["민감 데이터"]
  R --> R4["호출 빈도"]
```

## 예시
```python
interrupt_on = {
    "delete_file": {"allowed_decisions": ["approve", "edit", "reject"]},
    "write_file":  {"allowed_decisions": ["approve", "reject"]},
    "read_file": False,
}
```
- 업무: 고객 메일 초안 작성은 자동, 외부 발송은 승인, 환불 처리는 수정까지 허용하는 승인.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 위험도별 승인 | 도구별로 게이트 수준을 달리함 |
| [사람 승인 게이트](#human-approval-gate) | 게이트 개념 전체 |
| [도구 안 interrupt](#tool-level-interrupt) | 도구에 승인 로직을 심는 방법 |
| 전부 승인 | 안전하지만 승인 피로가 큼 |

## 더 읽을거리
- [Deep Agents Human-in-the-loop](https://docs.langchain.com/oss/python/deepagents/human-in-the-loop) — interrupt_on 위험 단계 예시(열어 확인).
- [LangGraph Interrupts](https://docs.langchain.com/oss/python/langgraph/interrupts) — interrupt 패턴(열어 확인).
