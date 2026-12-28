# 미분 가능 시뮬레이터 비교 (Warp·Brax·MJX)

> MJX·Brax·Warp·MuJoCo Warp 등은 이름은 비슷해도 **접촉을 어떻게 다루고 기울기를 어디까지 주는지**가 서로 다르다. 같은 과제에서도 기울기의 정확도·속도·메모리가 크게 달라 도구 선택이 결과를 좌우한다.

## 쉽게 말하면
같은 지도 앱이라도 어떤 앱은 지름길(접촉)을 계산하지 않고 대충 직선으로 안내한다. 미분 가능 시뮬레이터도 "접촉을 얼마나 정확히 미분하나"가 제품마다 다르니, 로봇이 걷게 하려면 어떤 도구가 내 문제에 맞는지 먼저 본다.

## 자세히
출처는 ∇Mimic 논문(arXiv 2610.41654)의 비교표를 직접 읽은 것이다. 이 표는 저자가 만든 엔진(NablaEngine)을 홍보하는 쪽에 있어 **저자 측정치**로 읽어야 하며, 다른 논문들과 모델·하드웨어가 달라 수치를 서로 비교하면 안 된다.
- **MJX**(MuJoCo의 JAX 구현): 이 논문의 G1 모델에서는 "순방향 모드 미분만" 가능, 4096개 월드 한 스텝 약 255 ms(순방향만). 다른 논문 검색 요약은 MJX가 솔버 수렴해 대신 반복 경로를 미분해 메모리가 반복 횟수에 비례한다고 한다.
- **Brax**: JAX 자동 미분, 페널티(스프링) 접촉이라 단순화된 부드러운 접촉. 검색 요약에는 긴 시간 범위에서 유한하지 않은 기울기가 나오고, 단단한 파렛트 장면의 QP 파이프라인은 비유한 기울기를 낸다는 보고가 있다.
- **Warp**: 수반(adjoint) 커널을 자동 생성해 기울기를 지원(수치 비교 없음). **MuJoCo Warp**는 어떤 릴리스에서도 미분 불가이며 수반은 열린 풀 리퀘스트에만 있다. 같은 표에서 순방향 6.17 ms, 풀 리퀘스트 수반 포함 20.98 ms.
- **PhysX(Isaac Lab)**: 전체 접촉 동역학의 기울기 없음(순방향 27.5~54.1 ms). **MuJoCo C**: 유한 차분만. **Newton/Genesis**: 미분 모드가 있으나 접촉 법선을 고정하거나 일부 충돌 연산에 기울기가 없다.
- **NablaEngine(저자 엔진)**: MuJoCo 전체 접촉 동역학의 해석적 수반, 순방향 1.23 ms·기울기 포함 1.78 ms. 자기 주장으로 MuJoCo Warp 수반 대비 11.8배, 순방향 5.0배 빠르고 float64 유한 차분과 중앙값 상대 오차 약 10⁻⁵. 그러나 Unitree G1 한 로봇·평지로 한정되고, 접촉 결정은 고정하며 두 기하 이벤트의 미분은 동결한다.
- **일반 교훈**: 같은 이름의 "미분 가능"이어도 접촉 모델·미분 방식·메모리 구조가 달라 [접촉 기울기 문제](#contact-gradient-problem)가 다르게 나타난다. 도입 전 [유한 차분 검증](#finite-difference-check)으로 기울기를 직접 확인한다. 후속 논문(Ostrich)은 MJX 같은 테이프 방식이 접촉 때문에 작은 타임스텝이 필요하고 역전파 메모리가 스텝 수 T에 선형이라고 지적한다(검색 요약).

## 그림으로 보기
```mermaid
flowchart TB
  Q{"무엇이 필요한가?"} -->|"빠른 순방향만"| A["MuJoCo Warp<br/>PhysX"]
  Q -->|"JAX 생태계 기울기"| B["MJX·Brax<br/>접촉 한계 확인"]
  Q -->|"수반 커널 직접"| C["Warp"]
  Q -->|"특정 로봇 정확한 접촉 기울기"| D["전용 엔진 연구"]
```

```mermaid
flowchart LR
  E["엔진 선택"] --> V["유한 차분으로 기울기 검증"]
  V --> L["학습 전 확인 완료"]
```

## 예시
- 같은 보행 과제를 MJX와 MuJoCo Warp로 돌려 속도·기울기 정확도를 비교해 보고 선택한다.
- 연구 논문의 엔진 비교표를 읽을 때는 누가 어떤 로봇·GPU에서 쟀는지 먼저 확인한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 순방향 속도 | 시뮬만 빠름. 기울기 유무와 별개 |
| 미분 가능 | 기울기가 존재 ≠ 기울기가 정확 |
| [PPO](#ppo) 병렬 시뮬 | 기울기 불필요. 샘플로 학습 |
| [접촉 기울기 문제](#contact-gradient-problem) | 엔진마다 다르게 나타나는 핵심 난점 |

## 더 읽을거리
- [∇Mimic: Ultra-Efficient Humanoid Control with Differentiable Simulation](https://arxiv.org/html/2610.41654) — 직접 읽음(앞 10만 자). 저자 엔진 홍보 논문임에 주의.
- [Ostrich: Taking Large Strides Through Stiff Contact in Differentiable Dynamics](https://arxiv.org/pdf/2609.08800) — 검색 요약만 확인.
- [End-to-End and Highly-Efficient Differentiable Simulation for Robotics](https://simple-robotics.github.io/publications/simple-gradients/static/paper/simple2024gradients.pdf) — 검색 요약만 확인.
