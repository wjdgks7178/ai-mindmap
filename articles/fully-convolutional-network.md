# 완전 합성곱 신경망(FCN)

> 분류용 CNN의 마지막 완전연결층을 합성곱층으로 바꿔, 임의 크기의 이미지를 넣으면 같은 크기의 픽셀별 예측 지도를 내놓게 한 구조. Long, Shelhamer, Darrell(CVPR 2015)이 의미 분할에 딥러닝을 본격 도입한 논문이다.

## 쉽게 말하면
기존 분류 CNN은 사진을 보고 "고양이"라는 **한 단어** 답을 낸다. FCN은 사진 위에 투명 종이를 올리고 픽셀마다 색을 칠하는 식으로 "여기는 고양이, 저기는 소파"를 **그림 전체로** 답한다. 질문 하나에 한 줄 답이 아니라, 질문 한 장에 답안 한 장을 돌려주는 셈이다.

## 자세히
- **핵심 아이디어**: AlexNet·VGG·GoogLeNet 같은 분류 네트워크의 완전연결층을 1×1 합성곱으로 해석해, 입력 크기에 제한 없이 "공간 출력 지도"를 얻는다. 이를 픽셀 대 픽셀로 종단간(end-to-end) 미세조정한다.
- **업샘플링**: 깊은 층은 해상도가 1/32로 줄어 있으므로 **전치(역) 합성곱**으로 원래 크기로 키운다.
- **스킵 구조**: 깊고 거친 의미 정보(무엇인가)와 얕고 세밀한 외형 정보(어디인가)를 더한다. FCN-32s(스킵 없음) → FCN-16s(pool4 결합) → **FCN-8s**(pool3 결합)로 경계가 정교해진다. 한 정리에서는 val 평균 IU가 16s 62.4, 8s 62.7로 pool3 스킵의 이득은 작았다.
- **성능(버전 주의)**: 원 CVPR 판은 PASCAL VOC 2012에서 평균 IU 62.2%(기존 대비 20% 상대 향상), 한 장 추론 약 1/3초. 2016년 확장판(arXiv 1605.06211)은 67.2%로 갱신하고 PASCAL-Context를 추가했다. 인용할 때 어느 판인지 밝혀야 한다.
- **한계**: 1/8까지만 복원해 경계가 뭉개지고, 개체를 구분하지 못한다(인스턴스 분할이 아님). 후속으로 U-Net, DeepLab, Mask R-CNN이 나왔다.

## 그림으로 보기
```mermaid
flowchart LR
    I["입력 이미지<br/>임의 크기"] --> C["합성곱 층들<br/>해상도 1/32"]
    C --> U["전치 합성곱<br/>업샘플링"]
    U --> O["픽셀별 클래스 지도"]
```

```mermaid
flowchart TB
    P3["pool3<br/>세밀"] --> F8["FCN-8s"]
    P4["pool4"] --> F16["FCN-16s"]
    P5["pool5<br/>의미 풍부"] --> F32["FCN-32s"]
    F32 --> F16 --> F8
```

## 예시
- 자율주행 장면: 카메라 한 장에서 도로·차선·보행자 픽셀을 한 번에 칠한다.
- 의료 영상: 장기 경계를 픽셀 단위로 분할(U-Net은 FCN의 변형).
- 코드: torchvision에 `fcn_resnet50`이 있어 사전학습 가중치로 바로 추론할 수 있다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| FCN | 픽셀별 클래스 예측, 의미 분할 |
| 분류 CNN | 이미지 한 장에 라벨 하나 |
| [의미 분할 대 인스턴스 분할](#semantic-vs-instance-segmentation) | 클래스만 vs 개체까지 구분 |
| [이미지 분할](#image-segmentation) | 상위 개념 |

## 더 읽을거리
- [Long et al., Fully Convolutional Networks for Semantic Segmentation (arXiv 1411.4038)](https://arxiv.org/abs/1411.4038) — 원 논문 초록(직접 읽음)
- [확장판 (arXiv 1605.06211)](https://arxiv.org/abs/1605.06211) — 67.2% 갱신, PASCAL-Context
- [CVPR 2015 논문 PDF](https://openaccess.thecvf.com/content_cvpr_2015/papers/Long_Fully_Convolutional_Networks_2015_CVPR_paper.pdf)
