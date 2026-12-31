# CPU 폴백

> 가속기(Edge TPU·GPU·NPU)가 지원하지 않는 연산을 만났을 때 그 부분을 CPU로 되돌려 실행하는 동작. 모델은 돌아가지만, 가속기와 CPU 사이를 오가느라 기대한 만큼 빨라지지 않는 경우가 많다.

## 쉽게 말하면
고속도로(가속기)가 도중에 끊겨 있어 일반 국도(CPU)로 내려갔다 올라가야 하는 상황이다. 도착은 하지만, 국도 구간과 갈아타는 시간 때문에 고속도로 속도를 못 얻는다.

## 자세히
(출처: Google Coral 문서·검색 결과 요약, LiteRT delegate 공식 문서 열람 2026-12-31.)
- **왜 생기나**: 가속기마다 지원하는 연산과 데이터형이 정해져 있다. LiteRT 문서는 가속기가 "신경망의 모든 연산을 실행할 수 없다"고 말한다.
- **Edge TPU 컴파일러의 동작**(Coral 문서 요약): 지원되는 연산을 Edge TPU에 매핑하고 나머지는 CPU에 남긴다. 그래프에서 **처음 지원 안 되는 연산이 나오는 지점에서 둘로 쪼개며, 두 번 이상은 나누지 못한다.** 그래서 그 뒤에 지원되는 연산이 있어도 CPU에서 돈다. 컴파일 결과로 Edge TPU와 CPU에 각각 몇 개 연산이 갔는지 보여 준다.
- **흔한 원인**: 완전 정수 양자화가 안 된 모델(부동소수점 입력은 맨 앞 양자화 연산이 CPU에서 돈다), 지원되지 않는 연산(커뮤니티 사례: DEQUANTIZE 노드가 있으면 첫 합성곱 뒤에서 쪼개짐). 일부 YOLO 모델은 수백 개 연산이 CPU로 남았다는 보고가 있다(커뮤니티 글).
- **델리게이트가 데이터형을 거부하는 경우**: LiteRT 문서는 델리게이트가 모델의 데이터형을 처리하지 못하면 **모든 연산을 거부해 모델 전체가 CPU에서 실행**된다고 예를 든다(부동소수점 모델을 8비트 전용 델리게이트에 줄 때). 부분 분할 동작은 그 페이지에 설명이 없다.
- **고치는 법**: 모델을 가속기가 지원하는 연산으로 바꾼다(예: GELU 대신 ReLU6, Flatten 대신 GlobalAveragePooling — Coral 권고 요약), 완전 정수 양자화를 하고([사후 양자화](#post-training-quantization)), 변환 후 반드시 속도를 측정한다.
- **정확도**: 델리게이트는 CPU와 다른 정밀도로 계산하는 경우가 많아 소폭 정확도 차이가 날 수 있다.

## 그림으로 보기
```mermaid
flowchart LR
    A["입력 양자화"] --> B["합성곱 · 지원됨<br/>Edge TPU"] --> C["미지원 연산<br/>여기서 분할"] --> D["이후 전부 CPU"]
```

```mermaid
flowchart TD
    M["모델 변환"] --> K{"가속기가 모든 연산을<br/>지원하나?"}
    K -->|예| F["전부 가속기 · 가장 빠름"]
    K -->|일부| P["일부 CPU 폴백<br/>왕복 비용 발생"]
    K -->|데이터형 불일치| W["전체 CPU 실행"]
```

## 예시
- `edgetpu_compiler model.tflite` 실행 후 출력의 "Operations mapped to the Edge TPU / run on the CPU" 숫자를 보고 CPU 쪽 개수가 많으면 모델을 손본다.
- 교육: 같은 모델을 float 그대로와 완전 정수 양자화 후로 컴파일해 CPU 폴백 연산 수가 어떻게 바뀌는지 비교하게 한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| CPU 폴백 | 가속기가 못 하는 부분만(또는 전체를) CPU로 |
| [NPU](#npu) | 폴백이 일어나는 가속기의 한 종류 |
| 델리게이트 | 연산을 가속기에 넘기는 연결부, [TFLite](#tflite) 용어 |
| [Edge TPU](#edge-tpu) | 폴백 규칙이 컴파일러에 있음 |

## 더 읽을거리
- [TensorFlow models on the Edge TPU (Coral)](https://gweb-coral-full.uc.r.appspot.com/docs/edgetpu/models-intro/) — 컴파일러가 연산을 나누는 규칙(검색 결과로 확인한 요약).
- [LiteRT delegates](https://developers.google.com/edge/litert/performance/delegates) — 가속기 델리게이트와 미지원 연산의 처리.
