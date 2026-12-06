# 평균 풀링

> 특징 지도를 작은 블록으로 나눠 **각 블록의 평균값**을 남기는 축소 연산. 최대 풀링이 가장 강한 반응만 남긴다면 평균 풀링은 블록 전체의 평균적인 반응을 남긴다.

## 쉽게 말하면
반 학생들의 시험 성적을 요약할 때 "최고점만 기록"(최대 풀링)할지 "반 평균을 기록"(평균 풀링)할지의 차이다. 평균은 한 점수에 휘둘리지 않고 전체 경향을 보여 준다.

## 자세히
(PyTorch AvgPool2d 문서 기준)
- **연산**: 각 출력값은 커널 크기 창 안 값들의 평균이며, 창을 보폭만큼 옮긴다.
- **매개변수**: `kernel_size`(창 크기), `stride`(기본값은 kernel_size), `padding`(양쪽 암묵적 0 패딩, 유효 커널 크기의 절반 이하), `ceil_mode`(출력 크기 계산에서 올림 사용), `count_include_pad`(평균에 0 패딩을 포함할지), `divisor_override`(풀링 영역 크기 대신 고정 나눗수).
- **출력 크기**: 각 차원 floor((size + 2×padding − kernel_size)/stride + 1). ceil_mode는 결과를 1 줄일 수 있다.
- **파라미터**: 학습할 가중치가 없다(고정 함수). 풀링 층 공통 성질은 [최대 풀링](#max-pooling) 참고.
- **최대 풀링과의 차이**(해석): 평균은 배경 잡음까지 평균에 섞이지만 매끄러운 요약을 준다. 분류망의 마지막에 전체 지도를 평균 내어 한 값으로 줄이는 전역 평균 풀링도 흔하다(이 글의 출처에서 AdaptiveAvgPool2d는 확인하지 못했으므로 일반 지식으로만 언급).
- **주의**: `count_include_pad`에 따라 가장자리 평균 값이 달라진다.

## 그림으로 보기
```mermaid
flowchart LR
    B["2x2 블록: 1 3 / 2 8"] --> M["평균 3.5"]
```

```mermaid
flowchart TD
    A["특징 지도"] --> W["창 이동: kernel_size, stride"] --> O["각 창의 평균 → 작은 지도"]
```

## 예시
```python
import torch.nn as nn
pool = nn.AvgPool2d(kernel_size=2)   # stride 기본값 = 2
```
- 4개 칸 [1,3,2,8]의 평균은 3.5, 최대는 8이다. 교육에서는 같은 지도에 두 풀링을 적용해 결과 차이를 비교한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 평균 풀링 | 블록 평균 유지, 매끄러움 |
| [최대 풀링](#max-pooling) | 블록 최댓값 유지, 강한 반응 강조 |
| [보폭 합성곱](#strided-convolution) | 학습 가능한 필터로 줄임 |
| [풀링 층](#pooling-layer) | 상위 개념 |

## 더 읽을거리
- [PyTorch AvgPool2d 문서](https://docs.pytorch.org/docs/2.15/generated/torch.nn.AvgPool2d.html) — 매개변수와 출력 크기.
- [CS231n: Convolutional Networks](https://cs231n.github.io/convolutional-networks/) — 풀링 층 일반.
