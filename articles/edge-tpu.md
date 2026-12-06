# Edge TPU

> Google이 2018년 7월 발표한 기기용 소형 저전력 AI 추론 칩(ASIC). 데이터센터용 Cloud TPU와 달리 카메라·센서·휴대폰 같은 현장 기기에서 8비트 정수 모델을 돌리는 데 쓴다.

## 쉽게 말하면
Cloud TPU가 대형 발전소라면 Edge TPU는 손전등 건전지다. 크기와 전력은 아주 작지만 한 가지 일(이미 학습된 모델 실행)은 효율적으로 한다. 데이터를 멀리 보내지 않고 현장에서 바로 판단한다.

## 자세히
- **성능**: 약 4 TOPS를 2 W로, 즉 와트당 약 2 TOPS(Wikipedia 기준). 추론(순전파)만 하며 가벼운 전이 학습만 가능하다.
- **제품(Coral)**: 2019년 1월 개발자용 Coral 브랜드로 출시. Dev Board, 시스템 온 모듈, USB 가속기, mini PCIe·M.2 카드가 있다.
- **휴대폰**: Pixel 4(2019-10)의 Pixel Neural Core, 이후 Google Tensor(2021, Pixel 6)에 통합됐다.
- **모델 준비 순서**(Coral 문서): ① TensorFlow로 만들거나 전이 학습 ② TensorFlow Lite(.tflite)로 변환 ③ 완전 8비트 양자화(양자화 인식 학습 권장, 또는 대표 데이터셋을 쓰는 사후 양자화) ④ `edgetpu_compiler`로 컴파일 ⑤ 실행.
- **요구 조건**: int8/uint8 텐서, 컴파일 시점에 고정된 크기, 지원되는 연산만 사용. 부동소수 입출력은 양자화·역양자화가 CPU에서 돌아 느려진다.
- **CPU 폴백**: 지원되지 않는 첫 연산부터는 이후 전부 CPU에서 돈다. 작은 CPU 부분만 있어도 크게 느려질 수 있어 컴파일 결과를 Edge TPU 연산 하나로 만드는 것이 목표다.
- **한계**: 큰 언어 모델은 대상이 아니다. 비전 분류·검출 같은 작은 모델 위주다.

## 그림으로 보기
```mermaid
flowchart LR
    T["TensorFlow 모델"] --> L["TFLite 변환"] --> Q["8비트 양자화"] --> C["edgetpu_compiler"] --> E["Edge TPU에서 추론"]
```

```mermaid
flowchart TB
    G["모델 그래프"] --> U{"지원되지 않는 연산?"}
    U -->|"없음"| F["전부 Edge TPU"]
    U -->|"있음"| S["그 연산부터 CPU 실행"]
```

## 예시
- 공장 카메라에서 불량품을 판별하는 모델을 Coral USB 가속기에 올려 서버 없이 실시간 검사.
- 교육: 같은 이미지 분류를 클라우드 호출과 기기 내 추론으로 나눠 지연·프라이버시·비용을 비교한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| Edge TPU | 기기용 소형 추론 칩 |
| [TPU](#tpu) | 데이터센터용 학습·추론 가속기 계열 |
| [양자화](#quantization) | Edge TPU에 모델을 올리기 위한 필수 전처리 |
| [8비트 정수 추론](#int8-inference) | Edge TPU가 지원하는 유일한 연산 형식 |
| [bfloat16](#bfloat16) | 데이터센터 학습용, Edge TPU에서는 쓰지 않음 |

## 더 읽을거리
- [Tensor Processing Unit (Wikipedia)](https://en.wikipedia.org/wiki/Tensor_Processing_Unit) — Edge TPU 발표 시기, 성능, Pixel 통합.
- [Coral: TensorFlow models on the Edge TPU](https://gweb-coral-full.uc.r.appspot.com/docs/edgetpu/models-intro/) — 모델 준비 순서와 CPU 폴백 규칙(coral.ai에서 리디렉션).
