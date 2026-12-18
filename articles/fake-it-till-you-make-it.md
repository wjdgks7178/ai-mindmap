# 상수로 시작해 일반화(Fake It)

> TDD에서 테스트를 통과시키는 방법 중 하나. **먼저 정답 상수를 그냥 반환해 초록불을 만들고, 그 상수를 변수로 점차 바꿔 가며 진짜 코드로 일반화**한다. Kent Beck의 『Test-Driven Development: By Example』에 나오는 세 전략(Fake It·Obvious Implementation·Triangulation) 중 하나다.

## 쉽게 말하면
요리를 처음 배울 때 "완성 사진부터 똑같이 그려 보고, 맛은 천천히 맞춰 가는" 것과 같다. 일단 동작하는 껍데기를 빨리 만들어 안전한 발판을 확보하고, 그 위에서 조금씩 진짜 재료로 바꿔 나간다.

## 자세히
(Beck 책의 정리 노트 stanislaw.github.io를 2026-12-18에 열어 읽음 — 책 원문이 아니라 쪽수가 달린 요약 노트. 정의 인용도 그 노트의 것이다)
- **Fake It**: "Return a constant and gradually replace constants with variables until you have the real code."(노트 p.13) 어떻게 구현할지 **확신이 없을 때** 쓴다.
- **Obvious Implementation**: "Type in the real implementation."(p.13) **무엇을 칠지 알 때** 바로 진짜 코드를 쓴다. 노트에 따르면 Beck은 "모든 게 순조로울 때" 이 방법을 연달아 쓰다가, **예상 밖의 빨간 막대**가 나오면 Fake It으로 돌아간다. `plus()` 같은 단순 연산은 그냥 Obvious로 쓴다고 한다(p.154).
- **Triangulation**: "Abstract only when you have two or more examples."(p.153) 레이더 방향 탐지에서 두 수신기가 있어야 위치를 계산할 수 있는 데서 이름이 왔다. "정말로 올바른 추상화가 확실치 않을 때만" 쓴다(p.154).
- **작은 걸음**: Fake It과 Triangulation은 "teensy-weensy tiny steps"로 묘사된다.
- **함정(검색 결과의 논평)**: 삼각측량 없이 Fake It만 하면 **하드코딩된 값이 출시**될 수 있다. 가짜를 일반식으로 바꾸는 것은 두 번째 예시 테스트다.
- **AI 코딩과의 연결(해석)**: AI는 때로 테스트를 통과시키려고 특정 입력만 처리하는 하드코딩을 넣는다([특수 케이스 탐지](#special-casing-detection)). Fake It은 **의도된** 임시 단계이고, 다음 테스트(삼각측량)로 반드시 일반화해야 한다는 점이 다르다.

## 그림으로 보기
```mermaid
flowchart TD
    R["빨강: 테스트 add(2,3)==5 실패"] --> F["Fake It: return 5"]
    F --> G["초록"]
    G --> T["Triangulation: 두 번째 예 add(10,7)==17 추가"]
    T --> R2["다시 빨강"]
    R2 --> GEN["일반화: return a + b"]
    GEN --> G2["초록 · 리팩터링"]
```
```mermaid
flowchart LR
    S["자신 있나?"] -->|"예"| O["Obvious Implementation"]
    S -->|"애매"| F["Fake It"]
    S -->|"추상화가 불확실"| T["Triangulation"]
    O -.->|"예상 밖 빨간 막대"| F
```

## 예시
```python
def add(a, b): return 5          # 1단계: 테스트 add(2,3)==5 통과(Fake It)
# 2단계: 테스트 add(10,7)==17 추가 -> 실패 -> 일반화
def add(a, b): return a + b      # 두 예시를 만족하는 진짜 구현
```
(위 두 단계의 통과·일반화는 이 글 작성 중 간단히 실행해 확인했다.)
- 환율 변환기: 먼저 `convert(100,"USD")→130000`을 상수로, 두 번째 통화 테스트를 더해 환율 표로 일반화.
- 교육 포인트: "일단 돌아가게 하고, 예시를 늘려 일반화한다"는 점진적 사고. 비개발자에게는 스케치→채색 비유가 쉽다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| Fake It | 상수 → 변수로 점진 일반화(임시 단계) |
| Obvious Implementation | 알면 바로 진짜 구현 |
| Triangulation | 예시 2개 이상일 때만 일반화 |
| [특수 케이스 하드코딩](#special-casing-detection) | 일반화 없이 테스트만 통과시키는 나쁜 지름길 |

## 더 읽을거리
- [Notes on "Test-Driven Development by Example" (stanislaw.github.io)](https://stanislaw.github.io/2016-01-25-notes-on-test-driven-development-by-example-by-kent-beck.html) — Fake It·Obvious·Triangulation의 정의와 쪽수(요약 노트)를 확인.
