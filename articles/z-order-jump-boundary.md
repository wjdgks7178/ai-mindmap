# Z-순서 경계 점프

> Z-순서에서는 공간에서 바로 옆에 있는 두 점이 **블록(사분면) 경계를 넘을 때 키 값이 크게 벌어질** 수 있다.

## 쉽게 말하면
Z자로 칸을 훑으면 한 줄 끝에서 다음 줄 처음으로 대각선 점프를 한다. 땅에서는 이웃인데 번호는 멀리 떨어진 칸이 생긴다.

## 자세히
(참고: Wikipedia Z-order 글은 이 점프를 직접 다루지 않는다. 아래는 곡선 구조에서 따른 설명과 Hilbert 글의 지역성 언급을 근거로 한 일반 설명이며 confidence 중간.)
- 비트 끼우기 구조상 상위 비트가 바뀌는 경계에서 z값이 급등한다.
- 그 결과 범위 질의가 여러 조각으로 갈라져 읽을 파일이 늘 수 있다.
- Hilbert 곡선은 연속적이라 이 점프가 없고 "더 나은 순서 보존"으로 제안된다([비교](#hilbert-curve)).
- 완화: [BIGMIN](#bigmin-litmax)으로 불필요한 구간 건너뛰기.

## 그림으로 보기
```mermaid
flowchart LR
  A["칸 A (경계 왼쪽)"] -->|공간에서 이웃| B["칸 B (경계 오른쪽)"]
  A -.->|z값 차이 큼| B
```

## 예시
좌표 (3,0)과 (4,0)은 바로 옆이지만 z값은 크게 차이 난다(x의 최상위 비트가 바뀜).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| Z-순서 점프 | 경계에서 키 급변 |
| Hilbert | 연속, 점프 없음 |

## 더 읽을거리
- [Wikipedia: Z-order curve](https://en.wikipedia.org/wiki/Z-order_curve) — 직접 읽음.
- [Wikipedia: Hilbert curve](https://en.wikipedia.org/wiki/Hilbert_curve) — 지역성 비교.
