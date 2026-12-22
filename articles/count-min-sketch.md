# Count-Min Sketch

> 항목별 등장 횟수를 **고정된 작은 메모리**로 근사하는 확률적 자료구조. 해시 함수 d개로 w칸짜리 카운터 행 d개를 갱신하고, 조회는 각 행 값 중 **최솟값**을 쓴다. 절대 과소추정하지 않고 과대추정만 한다.

## 쉽게 말하면
도서관에 책이 수억 권인데 대출 횟수를 책마다 적을 칸이 없다. 그래서 책 번호를 여러 방식(해시)으로 접어서 작은 달력 여러 장에 눈금을 찍는다. 어떤 책의 대출 횟수를 알고 싶으면 그 책이 찍힌 눈금들을 각각 읽고 **가장 작은 값**을 고른다. 다른 책과 칸을 공유해 부풀려진 값은 많아도, 모든 달력이 동시에 크게 부풀려질 확률은 낮기 때문이다.

## 자세히
(Aspnes의 Yale 강의 노트 "Data Stream Computation"의 Count-Min 절을 읽고 정리. 원논문 Cormode·Muthukrishnan 2005 PDF는 내려받지 못해 직접 확인하지 못했다.)
- **구성**: 카운터 2차원 배열, 너비 w = ⌈e/ε⌉, 깊이 d = ⌈ln(1/δ)⌉. ε는 오차 한도, δ는 실패 확률. 각 행은 서로 독립인 pairwise independent 해시 집합에서 뽑은 함수를 쓴다.
- **갱신**: 스트림 항목 (i, c)가 오면 모든 행 j에서 c[j, h_j(i)] += c.
- **조회**: â_i = min_j c[j, h_j(i)].
- **보장(비음수 증가분)**: a_i ≤ â_i (절대 과소추정 없음). 확률 ≥ 1 − δ로 과대추정 폭이 ε‖a‖₁ 이하(‖a‖₁은 전체 횟수 합 N).
- **증명 개요**: 충돌 확률이 1/w ≤ ε/e라 한 행의 기대 잡음이 (ε/e)N 이하 → 마르코프 부등식으로 한 행이 한도를 넘길 확률 < 1/e → d개 행이 모두 나쁠 확률 ≤ e^(−d) ≤ δ.
- **공간·시간**: 카운터 수 (e/ε)·ln(1/δ). 갱신·조회 모두 d개 카운터만 만진다.
- **음수 갱신**: min이 깨져 중앙값을 쓰며, 같은 보장을 유지하려면 약 3배 너비·4배 깊이(대략 12배 공간)가 필요하다고 노트는 설명한다.
- **실무 주의(검색 결과 인용)**: Ting의 연구는 최악 경우 보장이 느슨해 실제 질의 하나의 오차를 말해 주기엔 실용적이지 않다고 주장한다(원문 미열람).
- **추천 맥락**: Yi 외 2019 계열 logQ 보정의 빈도 추정에 쓰일 수 있고, 2025년 논문은 산업 환경에서 count-min sketch로 항목 빈도를 근사했다고 적는다([잘못된 Q 추정의 위험](#wrong-q-estimate-risk) 참고).

## 그림으로 보기
```mermaid
flowchart TD
    I["항목 i, 증가분 c"] --> H1["해시1 → 행1 열 h1(i)"]
    I --> H2["해시2 → 행2 열 h2(i)"]
    I --> H3["해시d → 행d 열 hd(i)"]
    H1 --> U["각 칸 += c"]
    H2 --> U
    H3 --> U
```
```mermaid
flowchart LR
    Q["조회 i"] --> R["각 행 값 읽기"]
    R --> M["min(...)"]
    M --> E["추정 â_i ≥ 실제 a_i"]
```

## 예시
```python
import numpy as np, math, mmh3
eps, delta = 0.001, 0.01
w, d = math.ceil(math.e/eps), math.ceil(math.log(1/delta))   # 2719 × 5
C = np.zeros((d, w), dtype=np.int64)
def add(x, c=1):
    for j in range(d): C[j, mmh3.hash(str(x), j) % w] += c
def est(x):
    return min(C[j, mmh3.hash(str(x), j) % w] for j in range(d))
```
ε=0.001, δ=0.01이면 약 2,719×5=13,595칸. 전체 이벤트 N = 1억 건일 때 과대추정 한도는 최대 약 10만(ε·N).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 정확한 해시맵 카운터 | 항목 수에 비례한 메모리 |
| Count-Min Sketch | 고정 메모리, 과대추정만 |
| Bloom filter | 있음/없음만, 횟수 없음(카운팅 변형은 있음) |
| [해시 간격 추정](#hash-frequency-estimator) | 도착 간격 EMA로 확률 추정하는 다른 방법 |

## 더 읽을거리
- [Data Stream Computation (Aspnes, Yale 강의 노트)](https://cs.yale.edu/homes/aspnes/pinewiki/DataStreamComputation.html) — 직접 읽음.
- [Count-Min Sketch 원논문 (Cormode·Muthukrishnan)](https://www.cs.tufts.edu/~nr/cs257/archive/graham-cormode/count-min.pdf) — 검색 결과로만 확인, 내려받지 못함.
