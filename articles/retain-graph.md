# retain_graph

> `backward()`는 기본적으로 **역전파가 끝나면 그래프의 중간값을 해제**한다. 같은 그래프로 한 번 더 역전파하려면 `retain_graph=True`가 필요하다.

## 쉽게 말하면
한 번 쓴 영수증 메모를 파쇄하지 않고 보관해야 같은 계산을 다시 검증할 수 있다.

## 자세히
(PyTorch autograd 노트 직접 확인. 해제 동작의 서술은 노트 앞부분에서 직접 읽지는 않았고, 그래프의 공유 부분에 `retain_graph=True`가 필요하다는 언급을 확인했다.)
- 문서: 여러 스레드에서 같은 그래프 일부를 공유하면 `retain_graph=True`가 필요하다. 공유 파라미터에 대한 **동시 `backward()` 호출은 `.grad`에서 경쟁**이 생길 수 있고 `torch.autograd.grad()`는 이를 피한다.
- 일반 사용: 같은 그래프에서 여러 손실을 각각 역전파하거나 헤시안 계산 등에서 쓴다. 메모리를 더 쓰므로 필요할 때만.

## 그림으로 보기
```mermaid
flowchart LR
  B1["backward 1"] --> K["그래프 유지(retain_graph=True)"]
  K --> B2["backward 2 가능"]
```

## 예시
GAN 학습에서 판별자·생성자 손실이 일부 그래프를 공유할 때 retain_graph를 쓰는 경우가 있다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 기본 | 역전파 후 중간값 해제 |
| retain_graph | 중간값 유지, 메모리 ↑ |

## 더 읽을거리
- [PyTorch: Autograd mechanics (2.15)](https://docs.pytorch.org/docs/2.15/notes/autograd.html) — 2026-12-10 기준 직접 읽음(마지막 약 8,900자 미확인).
