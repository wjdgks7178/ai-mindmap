# GGUF vs safetensors

> 둘 다 모델 가중치를 담는 파일 형식이다. safetensors는 텐서만 안전하고 빠르게 저장하고, GGUF는 텐서와 표준 메타데이터를 한 파일에 담고 양자화 종류가 많아 llama.cpp 계열의 로컬 추론에 맞춰져 있다.

## 쉽게 말하면
safetensors는 부품만 담은 택배 상자(안에 든 것은 숫자뿐이고 열어도 안전). GGUF는 부품과 조립 설명서·규격표가 함께 든 완제품 상자다. 설명서가 같이 있으니 실행 프로그램이 따로 설정을 안 찾아도 바로 돌릴 수 있다. 그래서 개인 컴퓨터에서 돌릴 모델은 GGUF, 학습·서버·연구용 모델은 safetensors로 흔히 배포된다(일반적 관행).

## 자세히
(확인: Hugging Face Hub 문서 "GGUF"와 "Safetensors" 직접 열람, 2026-12.)
- **safetensors**: pickle과 달리 텐서를 **안전하게** 저장하면서 zero-copy로 **빠른** 형식(문서 첫 문장). 필요한 텐서만 읽거나 일부 슬라이스만 읽을 수 있다(다중 GPU에 유용). transformers, mlx, candle, ComfyUI, diffusers 등에서 쓰인다. Hub의 권장 형식이기도 하다. pickle의 위험 메커니즘은 [pickle 보안](#pickle-security) 참고.
- **GGUF**: 빠른 로딩·저장에 최적화된 이진 형식으로 추론에 효율적이다. GGML 등 실행기용으로 설계됐고 llama.cpp 개발자 @ggerganov가 만들었다. PyTorch 등에서 개발된 모델을 GGUF로 변환해 쓴다. 허브 문서의 핵심 구분: safetensors 같은 텐서 전용 형식과 달리 **GGUF는 텐서와 표준화된 메타데이터를 함께 담는다**.
- **양자화 종류**: Hub 문서의 표에 F32·F16·BF16부터 Q8_K, Q6_K(6.5625 비트/가중치), Q5_K(5.5), Q4_K(4.5), Q3_K(3.4375), Q2_K(2.625), IQ 계열(IQ4_XS 4.25, IQ3_S 3.44, IQ2_XXS 2.06, IQ1_S 1.56 등), MXFP4, 레거시 Q4_0·Q5_0 등이 나열된다. 이름의 숫자가 대략 비트 수다([K-양자화](#k-quants), [비트당 가중치](#bits-per-weight)).
- **도구**: GGUF는 llama.cpp, LM Studio, GPT4All, Ollama에서 쓰이고 Hub에 메타데이터·텐서 정보 뷰어가 있으며 `ggml-org/gguf-my-repo`로 변환·양자화할 수 있다.
- **선택 기준(해석)**: 로컬 CPU/GPU 추론·메모리 절약 → GGUF의 양자화본. 학습·미세조정·서버 프레임워크·비양자화 가중치 → safetensors. 변환할 때는 원본 safetensors에서 GGUF를 만든다.

## 그림으로 보기
```mermaid
flowchart LR
  S["safetensors<br/>텐서만"] -->|"변환·양자화"| G["GGUF<br/>텐서 + 메타데이터"]
  G --> L["llama.cpp·Ollama·LM Studio"]
  S --> T["transformers·학습·서버"]
```
```mermaid
flowchart TD
  F["파일 형식"] --> A["safetensors: 안전·zero-copy·부분 읽기"]
  F --> B["GGUF: 메타데이터 포함·다양한 양자화"]
```

## 예시
Hugging Face에서 `Llama-2-7B-Chat-GGUF` 저장소의 Q4_K 파일을 받아 Ollama나 llama.cpp로 돌리는 것이 GGUF 사용이다. 같은 모델의 원본 가중치는 safetensors로 배포되어 transformers에서 불러온다(Hub 문서의 예 저장소를 인용한 설명).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [safetensors](#safetensors) | 텐서 전용, 안전·빠름 |
| GGUF | 텐서 + 메타데이터, 양자화 다양 |
| pickle(.bin/.pt) | 임의 코드 실행 위험이 있는 구형 방식 |
| [양자화](#quantization) | 정밀도를 줄이는 기법. GGUF가 그 결과를 담는 형식 |

## 더 읽을거리
- [GGUF (Hugging Face Hub 문서)](https://huggingface.co/docs/hub/en/gguf) — 정의·양자화 표(직접 읽음).
- [Safetensors (Hugging Face 문서)](https://huggingface.co/docs/safetensors/index) — 안전성·zero-copy(직접 읽음).
