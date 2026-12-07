# AlphaGo Zero의 연산 비용

> AlphaGo Zero 학습에 든 연산량. Epoch AI 추정으로 약 3×10²³ FLOPs. 백지 학습이 공짜가 아니라는 점을 보여 준다.

## 쉽게 말하면
사람 데이터가 필요 없다는 건 "교재비"가 없다는 뜻이지 "공부 시간"이 없다는 뜻이 아니다. 스스로 490만 판 이상 두는 데에 엄청난 컴퓨터 시간이 들었다.

## 자세히
(Wikipedia 「AlphaGo Zero」, DeepMind 블로그 기준)
- **연산량**: Wikipedia는 Epoch.ai의 추정으로 학습 비용을 **3e23 FLOPs**로 적는다(공식 수치가 아니라 외부 추정).
- **하드웨어**: 학습에는 64개의 GPU 워커와 19개의 CPU 매개변수 서버를 썼고, 추론에는 TPU 4개를 썼다. 한 시스템의 2017년 하드웨어 비용은 약 2,500만 달러로 인용된다(Wikipedia, 출처 확인 필요).
- **시간**: 3일(490만 번 자기 대국)에 AlphaGo Lee를 넘고, 40일에 이전 버전을 모두 능가.
- **효율**: DeepMind 블로그는 알고리즘 개선으로 훨씬 전력 효율적이 됐다고 주장한다 — AlphaGo Lee는 TPU 48개, Zero는 4개로 실행(대국 시점 하드웨어).
- **대비**: 사람 기보를 쓰는 대신 연산으로 데이터를 직접 만든 셈이다. 데이터 비용이 연산 비용으로 바뀐 것(해석).
- **단위 감각**(계산): 3e23 FLOPs를 1페타플롭스(10¹⁵ FLOP/s) 장비가 풀가동하면 3×10⁸초 ≈ 약 9.5년. 개별 칩이 아니라 대규모 병렬 자원으로 40일에 나눈 것으로 이해해야 한다(산술 해석).
- 현대 LLM 학습 연산량과 비교하면 규모 감각을 잡을 수 있으나, 수치는 추정이므로 인용할 때 출처와 "추정"을 함께 적는다.

## 그림으로 보기
```mermaid
flowchart LR
    D["사람 기보 데이터 비용"] --> X["제거"]
    X --> C["자기 대국 연산 비용<br/>≈ 3e23 FLOPs 추정"]
```

```mermaid
flowchart TB
    T["학습 40일"] --> G["64 GPU 워커 + 19 CPU 서버"]
    T --> I["추론: TPU 4개"]
```

## 예시
- 교육 자료: "AI 성능 = 데이터 + 연산 + 알고리즘" 설명에서 연산 항목의 대표 사례.
- 3e23 FLOPs ÷ 10¹⁵ FLOP/s 계산 연습으로 연산량 감각 익히기.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| FLOPs | 총 부동소수점 연산 횟수(총량) |
| FLOPS | 초당 연산 능력(속도) |
| 학습 비용 | 한 번의 훈련 |
| 추론 비용 | 사용할 때마다 드는 비용 |

## 더 읽을거리
- [AlphaGo Zero (Wikipedia)](https://en.wikipedia.org/wiki/AlphaGo_Zero) — 3e23 FLOPs 추정, 하드웨어
- [AlphaGo Zero: Starting from scratch](https://deepmind.google/discover/blog/alphago-zero-starting-from-scratch/) — TPU 4개 대 48개
