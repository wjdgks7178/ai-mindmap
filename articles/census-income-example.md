# Census Income 예시

> UCI의 Adult(Census Income) 데이터로 "학력과 소득의 관계"를 Facets Dive에서 보는 대표 예제. 데이터 시각화·ML 입문의 단골 데이터셋이다.

## 쉽게 말하면
미국 성인 4만 8천여 명의 나이·학력·직업 정보를 카드로 만들고, "연 소득이 5만 달러를 넘나?"를 색으로 표시해 펼쳐 보는 연습 문제다. 어떤 특징이 소득과 얽혀 있는지 눈으로 느낄 수 있다.

## 자세히
(UCI Machine Learning Repository, Facets 공식 페이지 기준)
- **데이터**: 인스턴스 48,842개, 특징 14개. 과제는 분류 — 한 사람의 연 소득이 5만 달러를 넘는지 예측. Barry Becker(Silicon Graphics)와 Ronny Kohavi가 기증했고 1996년 4월 30일 등록. `workclass`와 `occupation`에 결측값이 있다.
- **Facets Overview 사례**: 수치형 6개, 범주형 9개 특징을 학습·시험 세트로 비교. 분포 거리 정렬에서 라벨이 학습 `>50K`, 시험 `>50K.`(마침표)로 달라 보이는 문제를 발견([라벨 표기 불일치](#label-format-mismatch)).
- **Facets Dive 사례**: "Education-num"으로 행 기준 면 나누기, "Target"(5만 달러 초과 여부)으로 색칠해 학력이 오를수록 소득 높은 사람의 비율이 어떻게 변하는지 본다([면 나누기와 구간화](#faceting-bucketing)).
- **주의**(해석): 이 데이터는 1990년대 인구조사 기반이며 성별·인종 등 민감 특징이 있어 공정성 논의에도 자주 쓰인다. 현재 사회에 그대로 일반화하면 안 된다.
- 교육 활용(해석): 비개발자에게 "데이터를 눈으로 먼저 본다"를 가르치는 첫 사례로 적합하다. CSV로 불러 쓸 수 있다.

## 그림으로 보기
```mermaid
flowchart LR
    D["Adult 데이터 48,842명"] --> F["학력으로 행 나누기"] --> C["소득 5만 달러 초과로 색칠"] --> P["학력과 소득 패턴 관찰"]
```

```mermaid
flowchart TB
    A["Census Income"] --> B["Overview: 학습·시험 분포 비교"]
    A --> E["Dive: 개별 점 탐색"]
```

## 예시
- 수강생에게 "학력 외에 소득과 가장 얽힌 특징을 Dive로 찾아보라" 과제.
- `pd.read_csv`로 불러 `income`별 `education-num` 평균을 비교.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| Adult(Census Income) | 소득 분류용 표 형식 데이터 |
| 현대 인구통계 | 시점·분포가 다름 |
| MNIST | 이미지 입문 데이터 |
| [Facets Dive](#facets-dive) | 이 예제를 보여 주는 도구 |

## 더 읽을거리
- [UCI Adult 데이터셋](https://archive.ics.uci.edu/dataset/2/adult) — 크기·특징·출처
- [Facets (PAIR-code)](https://pair-code.github.io/facets/) — Overview·Dive 예시
