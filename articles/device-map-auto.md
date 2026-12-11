# device_map auto와 모델 분할

> Hugging Face Accelerate/Transformers에서 `device_map="auto"`를 주면, 한 GPU에 안 들어가는 모델의 층을 **GPU → CPU RAM → 디스크** 순으로 자동 배치해 추론할 수 있게 해 주는 기능.

## 쉽게 말하면
짐이 큰 이사에서 1톤 트럭(GPU)이 가득 차면 남은 짐은 승용차 트렁크(CPU RAM)에, 그래도 남으면 창고(디스크)에 맡기는 식이다. 운반 계획표(device_map)를 자동으로 짜 주지만, 창고에서 꺼내 올 땐 느리다.

## 자세히
(Accelerate 문서 "Loading big models into memory" 기준, API는 "실험 단계"로 표기됨)
- **문제**: 일반 로딩은 임의 초기화 모델 한 벌 + 체크포인트 한 벌, 총 2벌이 RAM에 올라간다(6B 모델이면 fp32 기준 24GB씩 48GB).
- **해법 3가지**: ① `init_empty_weights()`로 PyTorch `meta` 디바이스에 빈 모델 생성(RAM 0) ② 샤드(조각) 체크포인트 + `index.json` ③ `load_checkpoint_and_dispatch(..., device_map="auto")`로 층별 배치. 샤드면 최대 RAM 사용량은 가장 큰 샤드 크기.
- **배치 순서**: GPU 용량을 최대한 쓰고 → 남으면 CPU → 그래도 남으면 디스크(메모리 맵). 훅이 걸려 층 실행 직전 가중치를 GPU로 올렸다 바로 비운다.
- **옵션**: `"auto"`·`"balanced"`(GPU에 균등 분할), `"balanced_low_0"`(GPU 0은 출력 처리용으로 비움), `"sequential"`(GPU 0부터 채움). `max_memory={0:"10GiB","cpu":"30GiB"}`로 장치별 상한. CUDA 커널 로드로 1~2GB는 이미 쓰이니 여유를 둔다. `no_split_module_classes`로 잔차 연결 블록은 쪼개지 않는다. 결과는 `model.hf_device_map`으로 확인.
- **한계(문서 명시)**: 추론 전용(학습 불가), 순진한 모델 병렬이라 한 번에 한 GPU만 일함, 오프로드 가중치 프리페치 없음, 디스크 오프로드는 NVMe 아니면 매우 느림, 자동 맵이 CPU RAM을 과하게 쓸 수 있음(그럴 땐 일부를 디스크로).

## 그림으로 보기
```mermaid
flowchart TB
    M["모델 층 0…47"] --> G0["GPU 0: 층 0~21"]
    M --> G1["GPU 1: 층 22~47"]
    M -.->|넘치면| C["CPU RAM<br/>실행 직전 GPU로"]
    C -.->|넘치면| D["디스크<br/>가장 느림"]
```

## 예시
```python
from transformers import AutoModelForCausalLM
model = AutoModelForCausalLM.from_pretrained(
    "모델이름", device_map="auto", torch_dtype="auto",
    max_memory={0: "20GiB", "cpu": "30GiB"})
print(model.hf_device_map)
```
24GB GPU 한 장에 안 들어가는 30B bf16(약 60GB) 모델을 GPU+RAM으로 나눠 돌려 보는 장면. 속도는 느리다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| device_map auto | 한 프로세스가 층을 장치에 나눠 싣는 순진한 분할(추론) |
| 텐서·파이프라인 병렬 | 여러 GPU가 동시에 일하는 성능 지향 병렬 |
| [VRAM 어림 규칙](#vram-rule-of-thumb) | 분할이 필요한지 먼저 계산 |
| 양자화 | 모델 자체를 줄여 분할을 피함 |

## 더 읽을거리
- [Accelerate: Loading big models into memory](https://huggingface.co/docs/accelerate/concept_guides/big_model_inference) — 위 내용의 원문(열어서 읽음)
- [Accelerate: Model memory estimator](https://huggingface.co/docs/accelerate/usage_guides/model_size_estimator) — 분할 전 크기 계산
