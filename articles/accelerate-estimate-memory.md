# accelerate estimate-memory

> Hugging Face `accelerate`의 명령 `accelerate estimate-memory <모델>`은 모델 **가중치를 내려받지 않고 구조(config)만으로** 모델을 GPU에 올리는 데 필요한 메모리를 정밀도별로 계산해 보여 준다. 학습용 "Adam" 열은 어림값이라 정밀한 학습 계획에는 따로 계산이 필요하다.

## 쉽게 말하면
이사 전에 가구 목록만 보고 "트럭 몇 톤이 필요한지" 미리 계산해 주는 견적 서비스다. 가구를 실제로 옮겨 보지 않고도 견적을 내 준다. 다만 견적서의 "특수 작업" 항목은 대략값이니 실제 작업 전에 확인이 필요하다.

## 자세히
(확인: 이 루틴에서 `accelerate` 1.16.0, `torch` 2.16.0(CPU), `transformers`를 직접 설치해 아래 두 명령을 실행했다. 모델 가중치는 내려받지 않고 config만 불러왔다. 2026-12-29.)
- **사용법**: `accelerate estimate-memory bert-base-cased --library_name transformers`. `--dtypes float16 int8 int4`처럼 보고 싶은 정밀도를 고를 수 있다. 모델은 `meta` 디바이스에 빈 껍데기로 만들어 크기만 센다(가중치를 읽지 않는다는 뜻).
- **실행 결과 1 — bert-base-cased**:

| dtype | 가장 큰 층 | 총 크기 | Adam 학습 |
|---|---|---|---|
| float32 | 86.47MB | 413.18MB | 1.61GB |
| float16 | 43.23MB | 206.59MB | 826.36MB |
| int8 | 21.62MB | 103.29MB | N/A |
| int4 | 10.81MB | 51.65MB | N/A |

- **실행 결과 2 — Qwen/Qwen2.5-7B**: float16 총 크기 **13.17GB**, 가장 큰 층 1.02GB, "Adam 학습" **52.68GB**; int8 6.59GB; int4 3.29GB.
- **읽는 법**: ① **총 크기** = 가중치를 올리는 메모리. ② **가장 큰 층** = 한 층만 CPU/GPU로 오가는 오프로딩 시 최소 필요량 지표. ③ **Adam 학습** 열은 총 크기의 약 **4배**(float32 1.61GB ≈ 413MB×4, Qwen 52.68GB = 13.17GB×4). 정확히 4배가 나오는 것으로 보아 간단한 어림 규칙이다.
- **혼합 정밀도 학습과의 비교(해석)**: ZeRO 논문 식(16Ψ바이트)은 fp16 가중치 크기(2Ψ)의 **8배**이므로, 같은 단위에서 13.17GB × 8 ≈ **105GB**다(도구의 GB 단위 정의와 무관하게 비율로 비교). 도구의 52.68GB는 이의 절반 정도라서 **혼합 정밀도 학습의 실제 필요량보다 낮은 어림**이다. 활성화 메모리도 따로다([Adam 옵티마이저 상태](#adam-optimizer-states), [활성화 메모리](#activation-memory)).
- **추론 시**: 총 크기에 20% 안팎의 여유를 더해 어림한다([VRAM 어림 규칙](#vram-rule-of-thumb)). 이 도구는 KV 캐시·배치를 반영하지 않는다.
- **int8·int4의 N/A**: 이 도구는 양자화 정밀도의 Adam 학습량을 제공하지 않는다.
- **주의**: 모델이 `transformers`·`timm` 라이브러리로 올라와야 하고, 원격 코드가 필요한 모델은 `--trust_remote_code`를 요구할 수 있다(일반 안내).

## 그림으로 보기
```mermaid
flowchart LR
  C["모델 config만 내려받기"] --> M["meta 디바이스에 빈 모델 생성"]
  M --> S["파라미터 수·층별 크기 계산"]
  S --> T["정밀도별 표: 총 크기·최대 층·Adam 열"]
```
```mermaid
flowchart TD
  T["도구의 Adam 열 ≈ 총 크기 × 4"] --> D{"실제 학습 설정?"}
  D -->|"fp32 순수"| OK["대체로 근접"]
  D -->|"혼합 정밀도 Adam"| LOW["16Ψ에 못 미침: 별도 계산 필요"]
```

## 예시
```bash
accelerate estimate-memory Qwen/Qwen2.5-7B --library_name transformers --dtypes float16 int8 int4
```
결과: fp16 13.17GB / int8 6.59GB / int4 3.29GB. 24GB GPU 한 장에 4비트(3.29GB)는 여유 있게, fp16(13.17GB)은 KV 캐시를 감안해도 들어간다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| estimate-memory 총 크기 | 가중치만의 메모리 |
| 실제 추론 메모리 | 총 크기 + KV 캐시 + 오버헤드 |
| Adam 열 | 총 크기의 4배 어림 |
| 혼합 정밀도 학습 | 16Ψ바이트(계산식 별도) |
| [VRAM 어림 규칙](#vram-rule-of-thumb) | 계산의 상위 개념 |

## 더 읽을거리
- [Accelerate 문서: Model memory estimator](https://huggingface.co/docs/accelerate/usage_guides/model_size_estimator) — 공식 안내(열지 않음, 실행 결과는 직접 측정).
- [ZeRO 논문](https://arxiv.org/pdf/1910.02054) — 16Ψ 계산(직접 읽음).
