# 도구 설명 쓰는 법

> 에이전트에게 도구를 줄 때 **이름·설명·매개변수 이름**은 사실상 프롬프트다. 신입 직원에게 일을 넘기듯 숨은 맥락을 명시해서 쓰면 도구 선택과 호출 정확도가 크게 오른다.

## 쉽게 말하면
처음 출근한 직원에게 "고객 조회 프로그램"만 알려 주면 헤맨다. "이름이 아니라 고객 번호로 검색하고, 탈퇴 고객은 안 나오며, 결과가 많으면 첫 20건만 나온다"까지 알려 줘야 제대로 쓴다. 도구 설명도 같다.

## 자세히
(Anthropic Engineering, *Writing effective tools for agents*, 2025-09-11 — 직접 읽음)
- **신입에게 설명하듯**: 쿼리 형식, 낯선 용어, 리소스 간 관계처럼 머릿속에만 있는 맥락을 **명시적으로** 적는다.
- **모호하지 않은 매개변수 이름**: `user`가 아니라 `user_id`. 입출력은 엄격한 데이터 모델로 강제한다.
- **작은 수정의 큰 효과**: 도구 설명의 정밀한 개선이 Claude Sonnet 3.5의 SWE-bench Verified 최고 성능 달성에 기여했다고 글은 말한다.
- **도구 주석(annotations)**: 외부 세계 접근(open-world)이나 파괴적 변경 같은 성질을 표시할 수 있다.
- **쓸 내용 체크리스트(해석)**
  1. 무엇을 하는가(한 문장)
  2. **언제 쓰고 언제 쓰지 않는가**(비슷한 도구와의 경계)
  3. 입력 형식 예시(날짜 `YYYY-MM-DD`, ID 접두어 등)
  4. 출력에 무엇이 오는가, 너무 클 때 어떻게 잘리는가
  5. 흔한 오류와 대처
- **평가로 다듬기**: 현실적인 과제 수십 개로 평가하며 도구 호출 수·오류·토큰 사용을 기록하고, 중복 호출이 잦으면 설명이나 페이지 처리를 고친다. 개선은 보류 테스트로 과적합을 확인한다([보류 테스트](#held-out-tests)).

## 그림으로 보기
```mermaid
flowchart LR
    D["도구 설명·매개변수 이름"] --> A["에이전트가 읽음"]
    A --> C["도구 선택·인자 결정"]
    C --> R["결과 품질"]
    R --> E["평가 → 설명 수정"]
    E --> D
```
```mermaid
flowchart TD
    B["나쁜 예: user, query"] --> X["모호: 잘못된 호출"]
    G["좋은 예: user_id(숫자), search_text(2자 이상)"] --> Y["명확: 올바른 호출"]
```

## 예시
```json
{
  "name": "search_orders",
  "description": "주문을 검색한다. 고객 이름이 아니라 customer_id(예: C-1042)로 조회한다. 취소된 주문은 status=cancelled를 주어야 나온다. 결과는 최대 20건이며 더 필요하면 cursor를 사용한다. 고객 ID를 모르면 먼저 find_customer를 사용한다.",
  "input_schema": {"type":"object","properties":{"customer_id":{"type":"string"},"status":{"type":"string","enum":["open","shipped","cancelled"]},"cursor":{"type":"string"}},"required":["customer_id"]}
}
```
- 교육 포인트: 수강생의 사내 도구 설명을 "신입이 읽고 쓸 수 있나?"로 점검하기.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 도구 설명 | 언제·어떻게 쓰는지 알려 주는 텍스트 |
| [도구 스키마 설계](#function-calling-schema) | 이름·인자 정의 전반 |
| [도구 응답 설계](#tool-response-design) | 도구가 돌려주는 내용 |
| [도구 통합](#tool-consolidation) | 도구 개수·경계 설계 |

## 더 읽을거리
- [Writing effective tools for agents (Anthropic)](https://www.anthropic.com/engineering/writing-tools-for-agents) — 설명·평가 원칙(직접 읽음).
