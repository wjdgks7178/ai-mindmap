# TensorFlow Lite (LiteRT)

> Google이 만든, 학습이 끝난 모델을 휴대폰·임베디드 기기에서 가볍게 돌리는 추론 런타임. 모델을 `.tflite` 파일로 바꿔 싣는다. 지금은 **LiteRT**라는 이름으로 이어지며 PyTorch·JAX 모델도 변환할 수 있다.

## 쉽게 말하면
서버에서 만든 요리(큰 모델)를 도시락(작은 파일)에 담아 어디서나 데워 먹게 하는 포장·전자레인지 세트다. 도시락은 크기가 작고, 데우는 기기(CPU·GPU·NPU)는 환경에 맞춰 고른다.

## 자세히
(출처: Google AI Edge 공식 LiteRT 페이지 열람 2026-12-31. 이름 변경 시점은 해당 페이지에 적혀 있지 않아 확인하지 못했다.)
- **위치**: 이름은 TensorFlow Lite에서 시작했고, 현재 문서는 TensorFlow Lite를 LiteRT의 "검증된 기반"이라 부르며 기존 앱 이전 가이드를 제공한다.
- **작업 순서**: ① 변환 — PyTorch·JAX·TensorFlow 모델을 `.tflite`로 바꾼다(또는 사전 학습된 `.tflite`를 쓴다). ② 양자화 — LiteRT 양자화 도구로 사후 양자화([양자화](#quantization)). ③ 실행 — 앱에 넣고 가속기를 고른다.
- **가속**: CPU·GPU·NPU를 지원한다. 문서는 iOS의 Metal GPU와 Qualcomm NPU를 예로 든다. [Edge TPU](#edge-tpu) 같은 전용 칩도 8비트 `.tflite`를 요구하는 대표 사례다.
- **지원 환경**: 모바일(Android API 24+, iOS 15+), 데스크톱(Linux·macOS 12+·Windows, Python 3.9+), 웹(브라우저·Node.js), C++, 마이크로컨트롤러·임베디드.
- **생성형 AI**: LLM·확산 모델 지원을 내세우고, 그 위의 LiteRT-LM이 대화 관리, KV 캐시, 스트리밍 출력, 제약 디코딩, 멀티모달 입력, 도구 호출을 맡는다고 소개한다.
- **규모(주장)**: 25만 개 이상의 앱에서 쓰이며 YouTube·Gmail·Google 지도 같은 Google 앱도 포함한다고 문서가 말한다(구글 자체 수치).

## 그림으로 보기
```mermaid
flowchart LR
    A["PyTorch·JAX·TensorFlow 모델"] --> B["변환 .tflite"]
    B --> C["양자화 INT8 등"]
    C --> D["LiteRT 런타임"]
    D --> E["CPU"]
    D --> F["GPU"]
    D --> G["NPU·Edge TPU"]
```

```mermaid
flowchart TD
    S["서버·클라우드 추론"] -->|지연·개인정보·통신 비용| X["기기 안 추론<br/>LiteRT"]
```

## 예시
- 사진 앱에서 얼굴·물체 인식 모델을 기기 안에서 돌려, 사진을 서버로 보내지 않는다.
- 교육: 같은 이미지 분류 모델을 클라우드 API와 기기 안 실행으로 나눠, 지연 시간·개인정보·비용을 표로 비교하게 한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| TFLite·LiteRT | 기기용 추론 런타임·파일 형식(.tflite) |
| TensorFlow | 학습까지 하는 전체 프레임워크 |
| [Edge TPU](#edge-tpu) | `.tflite` 8비트 모델을 돌리는 전용 칩 |
| [양자화](#quantization) | 모델을 작게 만드는 처리, TFLite 변환 과정의 일부 |
| ONNX Runtime | 다른 형식·런타임 계열의 경쟁 도구(일반 지식) |

## 더 읽을거리
- [LiteRT overview (Google AI Edge)](https://developers.google.com/edge/litert) — 기능·플랫폼·작업 순서.
- [Edge TPU (이 지도)](#edge-tpu) — `.tflite` 컴파일 순서.
