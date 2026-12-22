# WRMF 손실

> 암묵적 피드백용 **신뢰도 가중 행렬 분해(Weighted Regularized Matrix Factorization)**의 목적함수. 모든 사용자×항목 쌍(관측 안 된 칸 포함)에 대해 선호 p_ui를 xᵤᵀyᵢ로 근사하되, 오차를 신뢰도 c_ui로 가중한다.

## 쉽게 말하면
시청 기록에서 "봤다"는 확실한 신호이고 "안 봤다"는 불확실한 신호다. WRMF는 모든 칸에 정답(봤다=1, 안 봤다=0)을 매기되, 많이 본 칸은 "정말 좋아한다"는 확신(가중치 큼)을, 안 본 칸은 약한 확신(가중치 1)을 준다. 그리고 확신이 큰 칸을 더 열심히 맞히도록 학습한다.

## 자세히
(Hu·Koren·Volinsky, "Collaborative Filtering for Implicit Feedback Datasets", ICDM 2008 — PDF를 변환해 읽음)
- **선호와 신뢰도**: p_ui = 1(r_ui > 0), 아니면 0. 신뢰도 c_ui = 1 + α·r_ui. 관측이 없어도 최소 신뢰 1이 있고, 증거가 늘수록 커진다. 논문 실험에서는 α = 40이 좋은 결과를 줬다.
- **목적함수(식 3)**: min Σ_{u,i} c_ui (p_ui − xᵤᵀyᵢ)² + λ(Σ‖xᵤ‖² + Σ‖yᵢ‖²). λ는 교차검증으로 정한다.
- **항이 m·n개**: 사용자 수 m × 항목 수 n 모두가 항이므로 몇십억에 달해 일반 SGD로 푸는 것이 어렵다고 논문은 말한다. 이 때문에 ALS를 쓴다.
- **닫힌형 해**: 항목 요인 Y를 고정하면 사용자 u의 최적해는 x_u = (YᵀCᵘY + λI)⁻¹ YᵀCᵘ p(u) (식 4). 항목 쪽도 대칭(식 5).
- **계산 요령**: YᵀCᵘY = YᵀY + Yᵀ(Cᵘ − I)Y로 분해한다. YᵀY는 사용자와 무관해 한 번만 계산하고, (Cᵘ − I)는 비영 원소가 n_u개뿐이라 사용자별 비용이 O(f²·n_u + f³)가 된다. 전체 비용은 O(f²N + f³m)(N = 비영 관측 수)로 **입력 크기에 선형**.
- **전형적인 값**: 요인 수 f는 20~200, 보통 10번 정도의 교대(sweep)에서 안정된다.
- **변형**: 신뢰도 함수는 c = 1 + α·log(1 + r/ε) 같은 다른 형태도 가능(Johnson 논문이 소개, [α 튜닝](#implicit-alpha-tuning) 참고).

## 그림으로 보기
```mermaid
flowchart LR
    R["관측 r_ui"] --> P["선호 p_ui = 1 또는 0"]
    R --> C["신뢰도 c_ui = 1 + α·r_ui"]
    P --> L["손실 Σ c_ui (p_ui − x·y)²"]
    C --> L
    L --> Reg["+ λ 정규화"]
```
```mermaid
flowchart TD
    A["Y 고정"] --> B["각 사용자 x_u 닫힌형 해"]
    B --> C["X 고정"]
    C --> D["각 항목 y_i 닫힌형 해"]
    D --> A
```

## 예시
- r_ui=0 (안 봄): p=0, c=1 → 가볍게 0에 맞춤. r_ui=5 (5번 시청): p=1, c=1+40×5=201 → 강하게 1에 맞춤.
- 구현: Python `implicit` 라이브러리의 ALS가 이 손실을 푼다(모델 이름은 라이브러리에서 확인).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 명시적 MF | 관측된 평점 칸만 오차 계산 |
| WRMF | 모든 칸을 계산하되 가중 |
| [로지스틱 MF](#logistic-mf) | 제곱오차 대신 로지스틱 확률 모델 |
| [부정 서브샘플링](#negative-subsampling-lmf) | 0 칸 일부만 쓰는 근사 |

## 더 읽을거리
- [Collaborative Filtering for Implicit Feedback Datasets (Hu, Koren, Volinsky, 2008)](http://yifanhu.net/PUB/cf.pdf) — 직접 읽은 원논문.
