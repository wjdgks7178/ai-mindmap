# 검증 세트 층화 추출

> 검증(개발) 세트를 뽑을 때 **전체 데이터의 클래스 비율을 그대로 유지**하도록 클래스별로 나눠 무작위로 뽑는 방법이다. 소수 클래스가 검증 세트에서 아예 빠지는 사고를 막는다.

## 쉽게 말하면
전교생 1,000명 중 3학년이 50명(5%)뿐인데 설문 대상 50명을 제비뽑기로 뽑으면 3학년이 0명일 수 있다. 층화 추출은 "학년별 비율대로 뽑기"다. 3학년 2~3명이 꼭 들어가 3학년의 의견도 측정된다.

## 자세히
- 약한 지도에서 사람 라벨 검증 세트는 소량이다(수십~수백 개). 소량 + 클래스 불균형이면 단순 무작위 추출이 소수 클래스를 놓치기 쉽다.
- scikit-learn 문서(교차 검증 절): 희귀 클래스가 있으면 분할에서 어떤 클래스가 없는 fold가 생길 수 있고, 이는 ROC AUC 같은 지표가 정의되지 않거나 `fit` 예외, `predict_proba` 열 누락으로 이어진다. 층화 분할은 상대 빈도를 대략 유지한다.
- 문서의 예: 50개 중 클래스0 45개·클래스1 5개일 때 `StratifiedKFold(n_splits=3)`는 각 테스트 fold에 클래스1이 1~2개 들어간다. 일반 `KFold`는 클래스1이 0개인 테스트 fold(`test - [17]`)가 나온다.
- 한 번 나누기는 `train_test_split(X, y, stratify=y)`. `stratify`는 클래스 라벨 배열이고 `shuffle=True`일 때만 쓸 수 있다. 분할은 여전히 무작위이되 클래스 안에서 이뤄진다.
- 주의(문서·일반 동작 기준): 모든 클래스가 최소 2개는 있어야 하고, 부분집합이 클래스 수보다 작으면 오류가 난다. 같은 환자·같은 문서가 여러 행이면 층화만으로는 부족해 그룹 단위 분할(`StratifiedGroupKFold`)이 필요하다. 층화는 fold를 균질하게 만들어 점수 편차를 작게 보이게 해 희귀 클래스의 불확실성을 가릴 수 있다고 문서가 경고한다.
- 연결: 검증 세트를 층화로 뽑아도 [개발 세트 오염](#dev-set-contamination) 문제는 별개로 남는다.

## 그림으로 보기
```mermaid
flowchart LR
  A["전체 1000건<br/>A 95% · B 5%"] --> R["단순 무작위 50건"]
  A --> S["층화 50건"]
  R --> R2["B가 0~1건일 수 있음"]
  S --> S2["A 47~48 · B 2~3건"]
```
```mermaid
flowchart TD
  D["데이터"] --> C1["클래스별로 나눔"]
  C1 --> C2["각 클래스에서 같은 비율로 무작위 추출"]
  C2 --> V["검증 세트"]
```

## 예시
```python
from sklearn.model_selection import train_test_split
X_pool, X_dev, y_pool, y_dev = train_test_split(
    X, y, test_size=100, random_state=0, stratify=y)
```
- 불량 5% 이하인 품질 검사 문서에서 검증 100건을 뽑을 때 불량이 최소 몇 건 들어가는지 먼저 센다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 층화 추출 | 클래스 비율 유지 |
| 단순 무작위 추출 | 전체에서 무작위, 소수 클래스 누락 가능 |
| 소수 클래스 오버샘플링 | 학습 데이터를 늘리는 처리. 검증 세트 비율은 보통 원래대로 둠 |
| [개발 세트 오염](#dev-set-contamination) | 어떻게 뽑았느냐가 아니라 얼마나 반복해 봤느냐의 문제 |

## 더 읽을거리
- [scikit-learn: Cross-validation](https://scikit-learn.org/stable/modules/cross_validation.html) — StratifiedKFold 예제와 설명.
- [train_test_split 문서](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.train_test_split.html) — `stratify` 매개변수.
