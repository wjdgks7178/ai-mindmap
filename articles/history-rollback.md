# 이력 되돌리기

> 사용자 이력에서 임의의 시청을 정답 라벨로 고르고, **그 이전의 행동만 입력**으로 넣어 "다음 시청"을 예측하게 하는 방식(rollback). 라벨 이후 정보가 새어 들어오는 것을 막는다.

## 쉽게 말하면
한 사람의 일기에서 어느 날을 골라 "이날 뭘 했을까?"를 맞히게 하면서, 그날 이후에 쓴 일기까지 보여 주면 반칙이다. 그날 이전 일기만 보여 줘야 진짜 예측이다.

## 자세히
(Covington 등, RecSys 2016, 3.4 Label and Context Selection)
- **일반 방식(5a)**: 협업 필터링에서 흔히 이력 중 임의의 아이템을 가리고 나머지로 맞히게 한다. 이러면 **미래 정보가 새고**(라벨 이후 시청도 입력) 비대칭 소비 패턴(시리즈는 순서대로, 장르는 인기작부터)을 무시한다.
- **YouTube 방식(5b)**: 임의의 시청을 골라 **그 이전 행동만** 입력으로 쓴다(rollback). 그 결과 "임의 시청 맞히기"보다 "다음 시청 맞히기"가 A/B 테스트에서 더 좋았다.
- **추가 요령**: 사용자당 학습 예제 수를 고정해 소수의 활동적 사용자가 손실을 지배하지 않게 한다. 정보를 일부러 숨겨 모델이 사이트 구조(예: 검색 직후 클릭)를 악용하지 않게 하는 것도 중요하다.
- **평가 교훈**: 대리 문제(surrogate problem) 선택이 A/B 성능에 큰 영향을 주지만 오프라인에서 측정하기 어렵다.
- 일반 ML 용어로는 시간 누수 방지·시간 분할([학습 마감일 이후 평가](#train-cutoff-date-eval)와 같은 맥락, 해석).

## 그림으로 보기
```mermaid
flowchart LR
    H["이력: a b c [라벨 d] e f"] --> R["라벨 d 이전 a b c만 입력"] --> P["d 예측"]
```
```mermaid
flowchart TD
    A["임의 시청 가리기: 미래 정보 누수"] --> B["이력 되돌리기: 이전만 입력"]
```

## 예시
```python
t = np.random.randint(1, len(seq))
x, y = seq[:t], seq[t]      # 라벨 이전만 입력
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 이력 되돌리기 | 라벨 이전만 입력 |
| 임의 가리기(leave-one-out) | 이후 행동도 입력(누수) |
| [GRU4Rec](#gru4rec)/[SASRec](#sasrec) | 순서를 쓰는 모델, 같은 원칙 |

## 더 읽을거리
- [Deep Neural Networks for YouTube Recommendations (RecSys 2016)](https://static.googleusercontent.com/media/research.google.com/en//pubs/archive/45530.pdf) — 3.4절, 그림 5.
