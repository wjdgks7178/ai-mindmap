# 테스트 대역 (mock·stub)

> 테스트에서 **외부 시스템(DB·결제·네트워크)을 대신하는 가짜 객체**의 총칭. 종류는 dummy, fake, stub, spy, mock이다.

## 쉽게 말하면
운전 연습을 진짜 도로 대신 연습장에서 하는 것처럼, 결제 서버에 진짜 돈을 보내는 대신 "항상 성공이라고 답하는 가짜 결제 서버"를 붙여 테스트한다.

## 자세히
(Martin Fowler, *Mocks Aren't Stubs*, Gerard Meszaros 분류 — 직접 읽음)
| 종류 | 설명 |
|---|---|
| Dummy | 매개변수 자리만 채우고 실제로는 쓰이지 않음 |
| Fake | 실제로 동작하지만 운영용으로는 부적합한 지름길(예: 메모리 DB) |
| Stub | 테스트 중 호출에 **정해진 답**을 돌려줌 |
| Spy | 스텁 + **어떻게 호출됐는지 기록** |
| Mock | 어떤 호출이 올지 **기대를 미리 설정**하고 검증 |
- **검증 방식**: 상태 검증(실행 후 결과 상태 확인)과 행동 검증(올바른 협력 객체 호출을 확인).
- **TDD 학파**: 고전파(Detroit)는 가능하면 실제 객체를 쓰고 불편할 때만 대역을 쓴다. 모키스트(London)는 흥미로운 행동의 협력자에 모두 mock을 쓴다.
- **AI 코딩과의 관계(해석)**: AI는 외부 연동을 흉내 내는 mock을 쉽게 만들어 주지만, mock이 현실과 다르면 **테스트는 통과해도 실제로는 실패**한다. 또 mock으로 검증 대상 로직 자체를 대체하면 아무것도 검증하지 못한다. 외부 계약(API 스펙)에 맞춘 fake를 쓰고, 중요한 경로는 통합 테스트로 한 번은 진짜 연동을 확인한다.
- **언제 쓰나**: 느리거나 비용이 드는 것, 비결정적인 것(시간·난수), 만들기 어려운 상황(장애·타임아웃).

## 그림으로 보기
```mermaid
flowchart LR
    T["테스트"] --> S["대상 코드"]
    S --> D["대역: 가짜 결제 서버"]
    D -.-> R["진짜 결제 서버(사용 안 함)"]
```
```mermaid
flowchart TD
    TD["테스트 대역"] --> Du["Dummy"]
    TD --> F["Fake"]
    TD --> St["Stub: 정해진 답"]
    TD --> Sp["Spy: 호출 기록"]
    TD --> M["Mock: 기대 검증"]
```

## 예시
```python
class FakePayment:           # fake: 실제로 동작하는 가벼운 구현
    def __init__(self): self.charged = []
    def charge(self, amount): self.charged.append(amount); return True
```
- 교육 포인트: "가짜로 통과한 테스트는 진짜를 보증하지 않는다"는 한계를 함께 가르친다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| Stub | 답을 돌려줌(상태 검증에 적합) |
| Mock | 호출을 검증(행동 검증) |
| [테스트 종류](#test-types) | 단위·통합·e2e 구분 |
| [보류 테스트](#held-out-tests) | 에이전트가 못 보는 테스트 |

## 더 읽을거리
- [Mocks Aren't Stubs (Martin Fowler)](https://martinfowler.com/articles/mocksArentStubs.html) — 분류와 TDD 학파(직접 읽음).
