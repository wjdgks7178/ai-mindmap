# ImageNet

> 약 1,420만 장의 이미지를 2만 개 넘는 범주로 분류한 대규모 데이터셋과 그 위에서 열린 연례 인식 대회(ILSVRC). 딥러닝 붐의 연료이자 시험장이었다.

## 쉽게 말하면
수능 같은 표준 시험지를 만들어 전 세계 연구팀이 같은 문제로 겨루게 한 것이다. 시험지가 크고 공통이어서 누가 진짜 나아졌는지 숫자로 비교할 수 있었다.

## 자세히
- **만든 사람**: Fei-Fei Li가 2006년 Princeton 시절 시작. 범주는 WordNet 명사에서 가져왔다.
- **규모(2010년 통계)**: 이미지 약 1,420만 장, 범주(synset) 약 21,800개, 약 100만 장에 경계 상자.
- **라벨링**: Amazon Mechanical Turk 작업자가 2008년 7월~2010년 4월에 라벨링. 167개국 약 4만 9천 명.
- **ILSVRC(2010~)**: 1,000개 클래스 대회. 2010 선형 SVM 71.8% top-5 정확도, 2011 SVM 오류율 25%, **2012 AlexNet 15.3%**([딥러닝 혁명](#deep-learning-revolution-2012)), 2015 Microsoft ResNet 3.57%로 추정 인간 수준 초과, 2017 SENet 2.251% 후 "해결됨"으로 선언하고 대회 종료.
- **비판**: 검증 라벨의 6% 이상이 틀렸다는 추정, 다른 연구는 약 10%가 모호하거나 오류. 분류 체계와 라벨에 편향이 들어 있어 2019·2021년에 "person" 범주를 걸러 냈고 2021년 ImageNet-1K 얼굴을 흐림 처리했다. 이는 [데이터 품질](#data-quality-for-ai)과 [데이터 라벨링](#data-labeling) 문제의 대표 사례다.

## 그림으로 보기
```mermaid
flowchart LR
    W["WordNet 범주"] --> C["이미지 수집"] --> L["Mechanical Turk 라벨링"] --> D["ImageNet"] --> I["ILSVRC 대회"]
```

```mermaid
flowchart LR
    A["2010 SVM"] --> B["2012 AlexNet 15.3%"] --> C["2015 ResNet 3.57%"] --> D["2017 종료"]
```

## 예시
- 교육: 데이터셋 하나가 분야 전체의 속도를 바꾼다는 사례. "내 업무 분야의 ImageNet은 무엇일까?" 토론.
- 비판적 시각: 벤치마크 점수가 높아도 라벨 오류·편향이 남을 수 있다는 점을 확인.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| ImageNet | 데이터셋 |
| ILSVRC | ImageNet 기반 연례 대회 |
| [AlexNet](#deep-learning-revolution-2012) | 2012 대회 우승 모델 |
| [벤치마크](#benchmarks) | 비교용 표준 시험의 일반 개념 |

## 더 읽을거리
- [ImageNet (Wikipedia)](https://en.wikipedia.org/wiki/ImageNet) — 규모·대회 연표·비판.
