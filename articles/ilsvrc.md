# ILSVRC 대회

> ImageNet Large Scale Visual Recognition Challenge. 2010~2017년 매년 열린 이미지 분류·탐지 대회로, 딥러닝 시대의 공식 경기장이었다.

## 쉽게 말하면
전 세계 연구팀이 같은 시험지(1,000종 이미지)로 매년 겨루는 올림픽이다. 해마다 신기록이 나오며 어느 방식이 이기는지 한눈에 보였다.

## 자세히
- **과제**: 객체·장면 분류와 탐지, 객체 위치 찾기.
- **데이터**: [ImageNet](#imagenet)에서 겹치지 않는 1,000개 클래스를 추린 목록, 학습 이미지 약 120만 장(출처의 정확한 수는 1,281,167).
- **우승 기록(Wikipedia)**: 2010 선형 SVM(분류 정확도 52.9%), 2011 XRCE의 Fisher 벡터 기반 선형 SVM(top-5 정확도 74.2%), **2012 AlexNet(top-5 84.7%)**, 2013 Clarifai의 CNN 앙상블과 OverFeat(위치), 2014 GoogLeNet과 VGGNet, 2015 ResNet(사람 수준 초과라고 서술), 2016 CUImage, 2017 Squeeze-and-Excitation Network(top-5 오류율 2.251%).
- **종료**: 주최 측은 벤치마크가 해결됐다고 보고 2017년을 마지막으로 선언.
- 의의: 2012년의 도약이 [딥러닝 혁명](#deep-learning-revolution-2012)의 신호탄이 됐고, 이후 [ResNet](#resnet) 등 구조 경쟁이 이어졌다. 벤치마크가 "해결"되면 새 벤치마크가 필요하다는 교훈도 준다([벤치마크](#benchmarks)).

## 그림으로 보기
```mermaid
flowchart LR
    A["2010 SVM"] --> B["2012 AlexNet"] --> C["2014 GoogLeNet·VGG"] --> D["2015 ResNet"] --> E["2017 종료"]
```

```mermaid
flowchart TB
    D["1000 클래스·120만 장"] --> T["연구팀 제출"] --> S["top-5 오류율로 순위"]
```

## 예시
- 교육: "우승 모델의 층 수 변화(8층→152층)"를 막대그래프로 그려 보기.
- 평가 설계 토론: 벤치마크가 포화될 때 다음에 무엇을 해야 하는가.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| ILSVRC | 대회(2010~2017) |
| [ImageNet](#imagenet) | 데이터셋 전체(약 1,420만 장 규모) |
| top-5 오류율 | 정답이 예측 상위 5개 안에 없을 비율 |

## 더 읽을거리
- [ImageNet Large Scale Visual Recognition Challenge (Wikipedia)](https://en.wikipedia.org/wiki/ImageNet_Large_Scale_Visual_Recognition_Challenge) — 연도별 우승 기록.
