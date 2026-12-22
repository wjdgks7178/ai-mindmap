# ALS vs SGD 실무 선택

> 행렬 분해를 학습하는 두 대표 방법 — 확률적 경사하강(SGD)과 교대 최소제곱(ALS) — 중 무엇을 고를지. 일반적으로 SGD가 더 쉽고 빠르지만, **병렬화가 필요하거나 암묵적(밀집) 데이터**일 때는 ALS가 유리하다.

## 쉽게 말하면
SGD는 평점 하나하나를 보며 요인을 조금씩 고치는 "한 건씩 수정" 방식이고, ALS는 "한쪽을 고정하고 다른 쪽 전체를 한 번에 정답으로 계산"하는 방식이다. 평점이 몇백만 건이면 한 건씩 도는 쪽이 간단하다. 반면 "안 본 칸"까지 전부 학습 데이터인 암묵 데이터에서는 한 건씩 돌면 끝이 없으니, 한 번에 수식으로 푸는 ALS가 낫다.

## 자세히
(Koren·Bell·Volinsky, "Matrix Factorization Techniques for Recommender Systems", IEEE Computer 2009 — PDF를 변환해 읽음)
- **SGD**: Simon Funk가 대중화. 학습 사례마다 오차 e_ui = r_ui − q_iᵀp_u를 구하고 q_i ← q_i + γ(e_ui·p_u − λq_i), p_u ← p_u + γ(e_ui·q_i − λp_u)로 갱신. "구현의 용이성과 비교적 빠른 실행 시간"이 장점.
- **ALS**: q와 p 둘 다 미지수라 목적함수는 볼록이 아니지만, 한쪽을 고정하면 이차식이 되어 최적해를 구한다. 번갈아 풀며 매 단계 목적함수를 줄인다.
- **저자의 판단**: "일반적으로 SGD가 ALS보다 쉽고 빠르지만, ALS가 유리한 경우가 최소 두 가지 있다." ① **병렬화** — 각 q_i, p_u를 서로 독립적으로 계산해 대규모 병렬화가 가능. ② **암묵적 데이터 중심 시스템** — 학습 집합을 희소하다고 볼 수 없어, 경사하강처럼 모든 사례를 하나씩 도는 것이 비현실적이며 ALS가 효율적으로 다룬다.
- **더 최근 근거**: 잘 튜닝한 iALS가 고차원(수천)에서 EASE·Mult-VAE와 경쟁한다는 보고가 있다([α·정규화 튜닝](#implicit-alpha-tuning) 참고). 이는 Koren 2009의 구분(암묵 데이터엔 ALS)을 뒷받침하지만, 구현·하드웨어에 따라 결과가 달라질 수 있다.
- **고르는 기준(요약)**: 명시적 평점·단일 머신·튜닝 편의 → SGD / 암묵적·대규모 분산·GPU 배치 → ALS. 이 요약은 위 두 근거를 합친 것이며 절대 규칙은 아니다.

## 그림으로 보기
```mermaid
flowchart TD
    Q{"데이터 종류"}
    Q -- 명시적 평점 --> A["SGD 먼저 시도<br/>쉽고 빠름"]
    Q -- 암묵적 피드백 --> B["ALS 고려<br/>0 칸까지 효율 처리"]
    B --> C{"병렬화 필요?"}
    A --> C
    C -- 예 --> D["ALS 병렬성 활용"]
    C -- 아니오 --> E["단일 머신 SGD"]
```
```mermaid
sequenceDiagram
    participant S as SGD
    participant A as ALS
    S->>S: 사례 1건 → 오차 → 요인 소폭 수정
    A->>A: 한쪽 고정 → 다른쪽 전체 닫힌형 해
```

## 예시
- 영화 평점 1,000만 건, 단일 서버: Funk식 SGD로 몇 에폭 돌린다.
- 구매·클릭 로그 + 안 본 칸까지 쓰는 WRMF, 사용자 수천만: Spark ALS 또는 GPU ALS.

## 헷갈리는 것과 비교
| 개념 | SGD | ALS |
|---|---|---|
| 갱신 단위 | 학습 사례 1건 | 사용자(또는 항목) 1명 전체 |
| 목적함수 | 어떤 손실이든 | 제곱 손실 + 가중에 적합 |
| 병렬화 | 충돌 처리 필요 | 쉬움([ALS의 병렬성](#embarrassingly-parallel-als)) |
| 암묵 데이터 | 0 칸 처리 곤란 | 효율적([WRMF 손실](#wrmf-loss)) |

## 더 읽을거리
- [Matrix Factorization Techniques for Recommender Systems (Koren·Bell·Volinsky, 2009)](https://datajobs.com/data-science-repo/Recommender-Systems-%5BNetflix%5D.pdf) — 직접 읽은 원문.
- [Revisiting the Performance of iALS (arXiv 2110.14037)](https://ar5iv.arxiv.org/html/2110.14037) — 최신 튜닝 결과.
