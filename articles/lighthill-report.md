# Lighthill 보고서

> 1973년 영국 과학연구위원회(SRC)의 의뢰로 James Lighthill이 쓴 AI 연구 평가 보고서. "조합 폭발을 못 풀었다"는 비판으로 영국 AI 지원이 크게 줄어든 계기가 됐다.

## 쉽게 말하면
새 사업부가 큰 약속을 하고 몇 년이 지나, 외부 감사관이 "작은 시연은 되는데 실제 규모에서는 안 된다"고 보고한 것과 같다. 보고서가 나오자 예산 담당자는 지원을 끊었다.

## 자세히
- **배경**: SRC가 1972년 Lighthill에게 AI 분야의 개인 평가를 의뢰했다. 보고서는 Sutherland, Needham, Longuet-Higgins, Michie의 반론과 함께 발표됐다.
- **세 범주**: A(고급 자동화: 문자 인식·미사일 유도 등 실용), C(뇌와 행동의 컴퓨터 모델 연구), B(A와 C를 잇는 다리, 로봇 만들기). B는 의도적으로 모호하게 두었고 실패로 평가했다.
- **핵심 비판**: 방법이 작은 문제에서만 통하고 현실 규모로 커지지 않는다. [조합 폭발](#combinatorial-explosion)을 해결하지 못했다. 인용: "어느 분야에서도 약속된 큰 영향을 내지 못했다."
- **토론**: 1973-05-09 런던 Royal Institution에서 Lighthill이 Michie, McCarthy, Gregory와 토론.
- **결과**: 영국 대부분의 대학에서 AI 연구 지원이 끝나 영국의 [AI 겨울](#ai-winter)에 기여했다.

## 그림으로 보기
```mermaid
flowchart LR
    A["SRC 의뢰 1972"] --> B["Lighthill 보고서 1973"]
    B --> C["조합 폭발<br/>해결 못함 비판"]
    C --> D["대학 AI 지원 중단"]
    D --> E["영국 AI 겨울"]
```

```mermaid
flowchart TB
    R["보고서"] --> A["A 실용 자동화"]
    R --> B["B 다리: 로봇"]
    R --> C["C 뇌 모델 연구"]
    B -.실패 평가.-> X["가장 큰 비판"]
```

## 예시
- 교육: "데모와 현실 규모의 차이"를 설명할 때 PoC가 운영에서 막히는 현대 사례와 겹쳐 본다.
- 정책 토론: 외부 평가 한 편이 연구 생태계를 바꿀 수 있다는 사례.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [AI 겨울](#ai-winter) | 시기 전체. 이 글은 그 방아쇠 중 하나 |
| [Perceptrons 책](#perceptrons-book) | 신경망 한계 증명. Lighthill은 정책 평가 문서 |
| DARPA 삭감 | 미국 쪽 지원 축소 사건 |

## 더 읽을거리
- [Lighthill report (Wikipedia)](https://en.wikipedia.org/wiki/Lighthill_report) — 범주·비판·결과 정리.
