# interrupt 사용 규칙

> LangGraph `interrupt()`를 안전하게 쓰려고 지켜야 할 네 가지: ① **재개하면 노드가 처음부터 다시 실행**되므로 앞쪽 부작용은 멱등하게 ② **bare `try/except`로 감싸지 않기** ③ 한 노드의 여러 interrupt는 **호출 순서를 고정** ④ payload는 **JSON 직렬화 가능한 값**만.

## 쉽게 말하면
**책갈피 없이 책을 덮고 나중에 첫 페이지부터 다시 읽는** 상황이다. 재개하면 노드는 처음부터 다시 읽기 때문에 앞 장에서 이미 했던 일(메일 발송)을 또 하면 안 된다. 또 "중단"은 사실 예외로 구현되어 있어 어설프게 예외를 잡아 버리면 중단 신호를 삼켜 버린다.

## 자세히
(LangGraph 문서 *Interrupts*, 직접 읽음)
1. **재개 시 노드 재실행**: 재개하면 노드가 **처음부터** 실행되어 `interrupt()` 앞의 코드가 **다시 돈다**. 부작용(결제·이메일·DB 쓰기)은 **멱등하게** 만들거나 `interrupt()` **뒤**에 둔다([멱등](#idempotency)).
2. **bare try/except 금지**: 일시정지는 **예외를 발생시켜** 작동하므로 넓은 `except`가 그것을 삼킨다. 특정 예외만 잡는다.
3. **호출 순서 고정**: 한 노드의 여러 interrupt는 재개 값과 **위치(순서)로 매칭**된다. 조건에 따라 건너뛰거나 순서를 바꾸거나 **비결정적 반복문** 안에서 호출하지 않는다.
4. **직렬화 가능한 payload**: 문자열·숫자·불리언·리스트·딕셔너리. 함수·클래스 인스턴스는 피한다.
5. **반복 입력 검증의 함정**: 입력 오류 시 재요청을 `while True` 안에서 `interrupt()`로 반복하면 재개마다 **앞선 반복이 재생**된다. 노드 호출당 interrupt 한 번 + 오류 메시지를 상태에 넣고 **조건부 엣지로 되돌아가는** 구조를 쓴다.
- **점검 요령(해석)**: 코드 리뷰 때 ① `interrupt()` 위의 줄에 쓰기·전송 호출이 있나 ② 주변에 `except Exception`이 있나 ③ `interrupt()`가 `if`·`for` 안에 있나를 본다. 단위 테스트에서 "재개 후 부작용이 한 번만 일어나는가"를 확인한다.

## 그림으로 보기
```mermaid
flowchart TD
    S["재개 호출"] --> R["노드를 처음부터 실행"]
    R --> B["interrupt() 앞 코드 다시 실행"]
    B --> I["interrupt()에서 재개 값 반환"]
    I --> A["이후 코드 실행"]
    B -.부작용이면.-> D["중복 실행 위험"]
```
```mermaid
flowchart LR
    X["try: interrupt() except Exception"] --> Y["중단 예외를 삼킴 → 멈추지 않음"]
    Z["except ValueError 처럼 구체적으로"] --> OK["정상 동작"]
```

## 예시
```python
# 나쁨: 이메일이 재개 때 또 발송됨, 그리고 중단 예외를 삼킴
def node(state):
    send_email(state["draft"])            # interrupt 앞의 부작용
    try:
        ok = interrupt("보낼까요?")
    except Exception:                      # 중단 신호까지 잡힘
        ok = False

# 좋음: 승인 뒤에 부작용, 구체적 예외만
def node(state):
    ok = interrupt("보낼까요?")
    if ok:
        send_email(state["draft"])
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [interrupt() 함수](#interrupt-function) | 멈추는 기능 자체. 이 노드는 안전하게 쓰는 규칙 |
| [멱등](#idempotency) | 같은 요청을 반복해도 결과가 같음 — 규칙 1을 지키는 방법 |
| [Command(resume)](#command-resume) | 재개 입력 |

## 더 읽을거리
- [LangGraph: Interrupts — Rules of interrupts](https://docs.langchain.com/oss/python/langgraph/interrupts) — 네 가지 규칙과 반복 검증 패턴(직접 읽음).
