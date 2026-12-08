# Pre-LN과 Post-LN

> 트랜스포머에서 레이어 정규화(LN)를 **잔차 덧셈 뒤**에 두면 Post-LN, **블록 안쪽(서브층 앞)**에 두면 Pre-LN이다. 위치 하나가 학습 안정성과 워밍업 필요 여부를 바꾼다.

## 쉽게 말하면
공장 라인에서 품질 검사를 "완제품이 나온 뒤 합쳐진 상태에서" 하느냐(Post), "부품이 작업대에 들어가기 전에" 하느냐(Pre)의 차이다. 검사 위치에 따라 출력 쪽에 몰리는 충격이 달라진다.

## 자세히
(Xiong 외, ICML 2020 "On Layer Normalization in the Transformer Architecture" 초록 기준)
- **Post-LN(원 트랜스포머)**: x → 서브층 → 더하기(잔차) → LN. 정규화가 잔차 경로 위에 있어 지름길 경로에도 LN이 들어간다.
- **Pre-LN**: x → LN → 서브층 → 더하기. 잔차 경로가 정규화를 거치지 않아 [잔차 연결의 기울기 흐름](#residual-connection-gradient-flow)이 깨끗하게 유지된다(해석).
- **논문의 주장**: 평균장 이론으로 보면 Post-LN은 초기화 시점에 출력층 근처 기울기의 기댓값이 크다. 이 상태에서 큰 학습률을 쓰면 불안정하므로 **학습률 워밍업**이 필요하다. Pre-LN은 초기 기울기가 안정적이라 워밍업을 없애도 되고, 여러 응용에서 기준 모델과 비슷한 결과를 더 적은 학습 시간·하이퍼파라미터 탐색으로 얻었다고 보고했다(논문 주장).
- **트레이드오프(일반 지식·해석)**: 많은 대형 모델이 Pre-LN 계열을 쓰는 이유가 학습 안정성이다. 다만 Pre-LN은 깊은 층의 기여가 상대적으로 작아진다는 지적이 있고, 일부는 최종 LN 추가나 변형(예: RMSNorm 사용)으로 보완한다. 이 부분은 이 글에서 출처를 열어 확인하지 않았다.
- **연결**: 정규화 위치 문제는 [기계 엡실론](#machine-epsilon)·[언더/오버플로](#underflow-overflow)와 같은 수치 안정성 이야기의 일부로도 읽힌다(해석).

## 그림으로 보기
```mermaid
flowchart LR
    subgraph POST["Post-LN"]
        A1["x"] --> S1["서브층"] --> P1["+"] --> N1["LN"]
        A1 --> P1
    end
```

```mermaid
flowchart LR
    subgraph PRE["Pre-LN"]
        A2["x"] --> N2["LN"] --> S2["서브층"] --> P2["+"]
        A2 --> P2
    end
```

## 예시
```python
# Post-LN
x = ln(x + sublayer(x))
# Pre-LN
x = x + sublayer(ln(x))
```
- 교육 포인트: 한 줄 위치 차이가 "워밍업 스케줄을 짜야 하는가"를 바꿀 수 있다 — 하이퍼파라미터가 아키텍처에 숨어 있는 사례.

## 헷갈리는 것과 비교
| 개념 | 위치 | 특징 |
|---|---|---|
| Post-LN | 덧셈 뒤 | 원 논문 구조, 초기 기울기 큼, 워밍업 필요(논문 주장) |
| Pre-LN | 서브층 앞 | 초기 기울기 안정, 워밍업 축소 가능 |
| 배치 정규화 | 배치 축 | 트랜스포머에서는 잘 안 씀(일반 지식) |
| [잔차 연결](#residual-connection-gradient-flow) | 덧셈 지름길 | LN 위치와 상호작용 |

## 더 읽을거리
- [Xiong 외, On Layer Normalization in the Transformer Architecture](https://arxiv.org/abs/2002.04745) — 초록만 확인(Post-LN 초기 기울기, 워밍업 제거).
