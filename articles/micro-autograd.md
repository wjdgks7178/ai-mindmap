# 미니 자동 미분 구현

> 스칼라 값 하나하나를 연산 기록과 함께 들고 다니며, 마지막에 연쇄 법칙을 거꾸로 적용해 모든 입력의 기울기를 구하는 작은 자동 미분 엔진. Karpathy의 micrograd가 대표 예다.

## 쉽게 말하면
계산 과정을 영수증처럼 전부 적어 둔다. 최종 금액이 틀렸을 때, 영수증을 맨 아래 줄부터 거꾸로 따라 올라가며 "이 항목이 금액에 얼마나 영향을 줬나"를 곱해 가면 모든 항목의 책임이 나온다. 이것이 역전파다.

## 자세히
(GitHub karpathy/micrograd README를 읽고, 같은 구조를 직접 구현해 숫자를 검증)
- **micrograd 개요**: 동적으로 만들어지는 DAG 위의 역방향 자동 미분 엔진. README는 엔진이 약 100줄, 신경망 라이브러리가 약 50줄이라고 소개한다. 스칼라만 다루므로 뉴런을 덧셈·곱셈으로 쪼갠다. 테스트는 PyTorch를 기준으로 기울기를 검증한다.
- **핵심 구조(내가 직접 구현한 버전, 약 40줄)**: `Value`는 `data`, `grad`, 자식 목록, 그리고 "내 기울기를 자식에게 흘려보내는" 클로저 `_backward`를 가진다. 연산자마다 로컬 미분만 안다: 덧셈은 `grad`를 그대로, 곱셈은 상대편 값을 곱해서 전달한다.
- **누적(`+=`)이 필수**: 같은 변수가 여러 곳에 쓰이면 기울기가 합산돼야 한다. `=`로 쓰면 틀린다.
- **backward()**: 출력에서 DFS로 위상 순서를 만들고, 출력 grad=1로 시작해 역순으로 각 노드의 `_backward`를 호출한다.
- **검증**: README 예제식(a=-4, b=2, relu·거듭제곱·나눗셈 혼합)을 내 구현에 넣으니 g=24.7041, a.grad=138.8338, b.grad=645.5773으로 README와 정확히 같았다. 작은 예 y=x²+x, x=3은 y=12, dy/dx=7(= 2x+1).
- **한계**: 스칼라 단위라 느리다. PyTorch는 텐서 단위로 같은 원리를 쓴다(해석).

## 그림으로 보기
```mermaid
flowchart LR
    x["x=3"] --> m["x*x = 9"]
    x --> p["+"]
    m --> p
    p --> y["y = 12"]
    y -.->|"grad 1"| p
    p -.->|"grad 1"| m
    m -.->|"2x = 6 + 직접 1 = 7"| x
```

```mermaid
sequenceDiagram
    participant F as 순전파
    participant T as 위상 정렬
    participant B as 역전파
    F->>T: 연산마다 자식 기록
    T->>B: 출력에서 입력 방향 순서
    B->>B: 노드마다 로컬 미분 × 위쪽 grad를 누적
```

## 예시
```python
class V:
    def __init__(s,d,ch=()): s.data=d; s.grad=0.0; s._ch=ch; s._bw=lambda:None
    def __mul__(s,o):
        r=V(s.data*o.data,(s,o))
        def bw(): s.grad+=o.data*r.grad; o.grad+=s.data*r.grad
        r._bw=bw; return r
```
(덧셈·거듭제곱·relu도 같은 패턴. 위 예의 `backward`는 위상 순서로 `_bw`를 역순 호출.)

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [중심 차분과 전방 차분](#central-vs-forward-difference) | 수치 미분은 근사. 자동 미분은 정확한 기울기 |
| 기호 미분 | 식 전체를 수식으로 전개. 자동 미분은 값에 대해 즉시 계산 |
| [위상 순서와 역전파](#topological-order-backprop) | 노드를 처리하는 순서가 왜 중요한지 |

## 더 읽을거리
- [karpathy/micrograd](https://github.com/karpathy/micrograd) — 작은 autograd 엔진과 README 예제
