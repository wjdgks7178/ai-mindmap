# 야코비안-벡터 곱 (JVP)

> **야코비안에 입력 방향 벡터를 곱한 값**(J·v). 입력을 v 방향으로 조금 움직일 때 출력이 어떻게 변하는지 알려 주며, 순방향 모드 미분이 계산한다.

## 쉽게 말하면
레버를 특정 방향으로 밀었을 때 계기판들이 어떻게 움직이는지 한 번에 보는 것이다.

## 자세히
(PyTorch 튜토리얼은 VJP(Jᵀ·v)를 다루고 JVP는 직접 다루지 않는다. 아래는 일반 수학이며 이 글에서 PyTorch 문서로 확인한 것은 아니다.)
- **JVP = J·v**, **VJP = Jᵀ·v**. 순방향 모드 자동 미분은 JVP를, 역방향 모드는 VJP를 효율적으로 계산한다.
- 입력이 적고 출력이 많으면 순방향이, 입력이 많고 출력이 적은(스칼라 손실) 딥러닝에서는 역방향이 유리하다.
- 그래서 PyTorch의 `backward()`는 VJP를 중심으로 한다([벡터-야코비안 곱](#vector-jacobian-product)).

## 그림으로 보기
```mermaid
flowchart LR
  V["입력 방향 v"] --> J["J·v: 순방향 모드"]
  U["출력 쪽 벡터 u"] --> T["Jᵀ·u: 역방향 모드"]
```

## 예시
입력 1개·출력 1000개 문제에서는 순방향 모드가 유리할 수 있다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| JVP | J·v, 순방향 |
| VJP | Jᵀ·v, 역방향 |

## 더 읽을거리
- [PyTorch Tutorials: Autograd](https://docs.pytorch.org/tutorials/beginner/blitz/autograd_tutorial.html) — 직접 읽음.
