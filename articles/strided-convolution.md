# 보폭 합성곱

> 풀링 층 대신 **보폭(stride)을 키운 합성곱**으로 특징 지도의 크기를 줄이는 방법. 줄이는 방식까지 학습 가능한 필터가 정한다.

## 쉽게 말하면
사진을 줄일 때 "구역별 최댓값만 뽑는 기계"(풀링) 대신 "두 칸씩 건너뛰며 훑는 학습된 돋보기"(보폭 합성곱)를 쓰는 것이다. 어떻게 요약할지를 데이터가 정한다.

## 자세히
(arXiv 1412.6806 초록, Stanford CS231n 기준)
- **논문**: "Striving for Simplicity: The All Convolutional Net"(Springenberg, Dosovitskiy, Brox, Riedmiller, 2014년 12월, ICLR 2015 워크숍). 합성곱 + 최대 풀링 + 완전 연결층이라는 통상 설계가 필요한지 묻는다.
- **발견**: 최대 풀링을 보폭을 키운 합성곱 층으로 대체해도 여러 이미지 인식 벤치마크에서 정확도 손실이 없었다. 이를 바탕으로 합성곱 층만으로 구성한 네트워크가 CIFAR-10, CIFAR-100, ImageNet에서 경쟁력 있거나 최고 수준의 결과를 냈다고 한다.
- **CS231n의 정리**: 풀링을 버리고 합성곱만 반복하며 가끔 큰 보폭으로 표현을 줄이는 구조다. 풀링을 버리는 것이 VAE·GAN 같은 생성 모델을 잘 학습하는 데 중요하다는 것이 발견되었다고 적는다.
- **크기**: [출력 크기 공식](#output-size-formula) (W−F+2P)/S+1에서 S=2면 대략 반으로 준다.
- **풀링과 비교**(해석): 풀링은 파라미터가 없고 고정 규칙, 보폭 합성곱은 파라미터가 있어 표현력이 크지만 계산과 학습 부담도 있다. 풀링이 버리는 75%의 정보를 학습된 방식으로 요약하게 하는 셈이다.
- 이 초록은 풀링 대체 시 속도·메모리 비교를 다루지 않는다.

## 그림으로 보기
```mermaid
flowchart LR
    A["특징 지도 W x W"] --> P["풀링: 고정 규칙으로 축소"] --> B["W/2 x W/2"]
    A --> C["보폭 2 합성곱: 학습된 필터로 축소"] --> D["W/2 x W/2"]
```

```mermaid
flowchart TD
    N["전통: 합성곱 + 풀링 + 완전 연결"] --> X["All Convolutional Net: 합성곱만, 가끔 큰 보폭"]
```

## 예시
```python
import torch.nn as nn
down = nn.Conv2d(64, 128, kernel_size=3, stride=2, padding=1)  # 해상도 1/2
```
- 생성 모델(GAN, VAE)의 인코더·판별기에서 풀링 대신 이 방식을 자주 쓴다(관행, 해석).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 보폭 합성곱 | 학습 가능한 필터로 축소 |
| [최대 풀링](#max-pooling) | 고정 규칙, 최댓값 |
| [평균 풀링](#average-pooling) | 고정 규칙, 평균 |
| [보폭과 패딩](#stride-padding) | 보폭의 기본 개념 |

## 더 읽을거리
- [Striving for Simplicity: The All Convolutional Net (arXiv 1412.6806)](https://arxiv.org/abs/1412.6806) — 풀링 대체 실험.
- [CS231n: Convolutional Networks](https://cs231n.github.io/convolutional-networks/) — 풀링 제거 논의.
