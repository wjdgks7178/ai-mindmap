# WARP 손실

> 정답(긍정) 항목이 목록의 **몇 번째에 있는지**를 샘플링으로 어림해, 순위가 낮을수록 더 크게 벌주는 순위 손실. 목록 맨 위의 정밀도(precision@k)를 높이는 데 맞춘 학습 방식이다(Weston 외, WSABIE, IJCAI 2011).

## 쉽게 말하면
선생님이 "정답을 1등으로 올려라"고 가르친다. 학생이 이미 1~2등이면 크게 혼내지 않지만 100등이면 호되게 혼낸다. 그런데 전체 순위를 매기려면 후보를 전부 점수 내야 해서 비싸다. WARP는 무작위로 오답을 하나씩 뽑아 "정답을 이긴 오답"이 나올 때까지 몇 번 뽑았는지로 현재 순위를 어림한다. 빨리 걸리면 순위가 낮은(나쁜) 것이다.

## 자세히
- **출처**: WSABIE(Weston·Bengio·Usunier, IJCAI 2011) 이미지 주석 논문. 순위 손실 L(rank)=Σαⱼ(α₁≥α₂≥…)를 쓰고 αⱼ=1/j를 택해 상위 순위에 가중을 둔다(Usunier 외 2009의 OWPC와 같은 계열). 직접 최적화는 비싸서 SGD와 샘플링 요령으로 근사한다.
- **알고리즘(논문 Algorithm 1)**: ① 학습 예시 (x, y)를 무작위로 고름 ② 정답이 아닌 라벨 ȳ를 무작위로 뽑고 N을 1씩 늘림 ③ f_ȳ > f_y − 1(마진 1 위반)이거나 N ≥ Y−1이 될 때까지 반복 ④ 위반을 찾았으면 L(⌊(Y−1)/N⌋)·|1 − f_y + f_ȳ|₊ 를 줄이는 기울기 한 걸음 ⑤ 가중치 노름 제약 투영. 순위를 (Y−1)/N로 어림하는 것이 핵심이다.
- **추천에서의 쓰임**: LightFM 등이 WARP를 구현한다. 긍정만 있는 암묵적 피드백에서 사용자 u의 긍정 i와 무작위 부정 j를 비교하고, 위반이 나올 때까지 부정을 다시 뽑는다. 추가 하이퍼파라미터는 마진과 샘플링 상한(cutoff).
- **BPR과 비교**(Ethan Rosenthal 글): BPR은 매 쌍마다 시그모이드로 갱신, WARP는 **위반일 때만** 갱신. BPR은 AUC, WARP는 precision@k를 겨냥. WARP는 초반엔 위반이 쉬워 빠르지만, 학습이 진행되면 위반을 찾기 위해 더 많이 샘플링해 느려진다. 글쓴이는 WARP가 더 잘 되었다고 보고하나 BPR 수치는 없다(경험담).
- **글의 실험 수치**(Sketchfab 데이터, LightFM): 기본값 test p@5 ≈ 0.034, 튜닝 후 0.0478, 항목 태그 특징을 더하면 0.0461(튜닝 후 오히려 낮음). 한 데이터 사례라 일반화는 금물.

## 그림으로 보기
```mermaid
flowchart TD
    A["사용자 u와 긍정 i 선택"] --> B["무작위 부정 j 뽑기<br/>N = N + 1"]
    B --> C{"j 점수 > i 점수 − 1 ?"}
    C -->|"아니오"| D{"N이 상한?"}
    D -->|"아니오"| B
    D -->|"예"| E["다음 사용자로"]
    C -->|"예"| F["순위 어림 = 전체/N<br/>가중해 기울기 갱신"]
```
```mermaid
flowchart LR
    Q["위반을 빨리 찾음<br/>N 작음"] --> R["순위 낮음 → 큰 벌점"]
    Q2["오래 걸림<br/>N 큼"] --> R2["순위 높음 → 작은 벌점"]
```

## 예시
```python
from lightfm import LightFM
model = LightFM(loss="warp", no_components=30)
model.fit(interactions, epochs=30)   # 긍정만 있는 암묵적 행렬
```
(LightFM README의 WARP 설명 기준. 버전별 옵션은 공식 문서로 확인.)

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| WARP | 위반 시에만 갱신, 순위 가중, 상위 정밀도 겨냥 |
| BPR | 매 쌍 갱신, 평균 AUC 겨냥([BPR 손실](#bpr-loss)) |
| [네거티브 샘플링](#negative-sampling-mf) | 부정 예시를 뽑는 일반 아이디어 |

## 더 읽을거리
- [WSABIE (IJCAI 2011)](https://www.ijcai.org/Proceedings/11/Papers/460.pdf) — WARP 정의와 Algorithm 1(PDF 텍스트 추출로 확인).
- [Learning to Rank Sketchfab Models with LightFM](https://www.ethanrosenthal.com/2016/11/07/implicit-mf-part-2/) — WARP vs BPR 실험과 단계 설명.
