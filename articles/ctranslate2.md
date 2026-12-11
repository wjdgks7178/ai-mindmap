# CTranslate2

> CTranslate2는 **트랜스포머 모델을 CPU·GPU에서 빠르고 가볍게 추론**시키는 C++/Python 엔진(MIT 라이선스)이다. 양자화·층 융합 등 최적화를 적용하며, [faster-whisper](#faster-whisper)가 이 위에서 돌아간다.

## 쉽게 말하면
같은 레시피(모델)로 요리하더라도, 일반 가정용 주방(범용 딥러닝 프레임워크)보다 **추론 전용으로 설계한 업소용 주방**이 훨씬 빠르게 낸다. 재료도 작게 포장하고(양자화) 동선도 줄인다(층 융합). CTranslate2가 그 업소용 주방이다.

## 자세히
(GitHub OpenNMT/CTranslate2 README 직접 읽음, 2026-12-11. 수치는 README 벤치마크로, 테스트한 설정에서만 유효하다고 명시돼 있음.)
- **무엇을 하나**: 훈련된 모델을 전용 형식으로 **변환**한 뒤 최적화된 런타임으로 실행. 가중치 양자화, 층 융합, 배치 재정렬 등으로 속도·메모리 비용을 줄인다.
- **지원 모델**: 인코더-디코더(Transformer, M2M-100, NLLB, BART, T5, **Whisper** 등), 디코더 전용(GPT-2, Llama, Mistral, Gemma, Qwen, Phi 등), 인코더 전용(BERT, RoBERTa 등).
- **정밀도**: FP16, BF16, INT16, INT8, AWQ INT4. 양자화로 디스크 크기가 약 4배 작아지고 정확도 손실은 미미하다는 설명.
- **하드웨어**: x86-64·ARM64 CPU(Intel MKL, oneDNN, OpenBLAS, Ruy, Apple Accelerate; 실행 시 AVX2 등 명령어 집합 선택), NVIDIA CUDA, AMD ROCm. Apple Metal은 실험적.
- **README 벤치마크(테스트 설정 한정)**: CPU OPUS-MT에서 Transformers 대비 약 3.6배(525.0 대 147.3 tokens/s), GPU OPUS-MT에서 약 5.7배(5,876 대 1,023 tokens/s), OpenNMT-py 대비 CPU 약 2.4배·GPU 약 3.7배(float16에서는 약 6배). 번역 품질(BLEU)은 대체로 유지.
- **쓰는 사례**: faster-whisper(음성 인식), 번역·요약 서버 등. LLM 서빙 전용 엔진(vLLM 등)과 달리 번역·음성·소형 인코더 모델의 효율적 로컬 추론에 강점이 있다(일반 지식).

## 그림으로 보기
```mermaid
flowchart LR
  M["학습된 모델<br/>HF·OpenNMT"] --> C["변환<br/>ct2-converter"]
  C --> F["CTranslate2 형식<br/>양자화 가능"]
  F --> R["최적화 런타임<br/>CPU·GPU"]
  R --> O["빠른 추론"]
```
```mermaid
flowchart TD
  CT["CTranslate2"] --> W["faster-whisper<br/>음성 인식"]
  CT --> T["번역 NLLB·OPUS-MT"]
  CT --> L["소형 LLM 추론"]
```

## 예시
- 명령 예: `ct2-transformers-converter --model openai/whisper-small --output_dir whisper-small-ct2 --quantization float16`
- 회의록 전사 서버를 CPU 서버에서 int8로 돌려 메모리를 줄임.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| CTranslate2 | 범용 트랜스포머 추론 엔진 |
| [faster-whisper](#faster-whisper) | CTranslate2 기반 Whisper 구현 |
| whisper.cpp | ggml 기반 별도 C++ 구현 |
| [양자화](#quantization) | CTranslate2가 쓰는 핵심 최적화 |

## 더 읽을거리
- [OpenNMT/CTranslate2 (GitHub)](https://github.com/OpenNMT/CTranslate2) — 기능·벤치마크, 직접 읽음.
- [SYSTRAN/faster-whisper (GitHub)](https://github.com/SYSTRAN/faster-whisper) — 이를 이용한 Whisper 구현, 직접 읽음.
