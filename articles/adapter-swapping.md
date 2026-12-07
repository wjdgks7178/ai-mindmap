# 어댑터 갈아 끼우기

> 하나의 기본 모델 위에 용도별 LoRA 어댑터를 여러 개 두고, 요청에 따라 어댑터를 바꿔 쓰는 운영 방식.

## 쉽게 말하면
같은 카메라 본체에 렌즈만 바꿔 끼워 풍경·인물·접사를 찍는 것과 같다. 무거운 본체(기본 모델)는 하나만 두고 가벼운 렌즈(어댑터)만 교체하니 보관과 전환이 쉽다.

## 자세히
(vLLM 공식 문서 「LoRA Adapters」, 2026-12-07 열람. 실제 서버는 띄워 보지 않았다.)
- **오프라인 사용(문서)**: 엔진을 `enable_lora=True`로 시작하고 `LoRARequest`(읽기 쉬운 이름, 고유 정수 ID, 어댑터 경로)를 `llm.generate`에 넘긴다.
- **서버 사용(문서)**: `vllm serve`에 `--enable-lora`와 `--lora-modules 이름=경로`를 주거나, `base_model_name`까지 기록하는 JSON 형태를 쓴다. 요청의 `model` 필드를 어댑터 이름으로 지정하면 그 어댑터가 쓰인다. 어댑터는 기본 모델과 함께 `/v1/models` 목록에 나온다.
- **용량 설정(문서)**: `max_loras`(동시에 활성화할 어댑터 수), `max_lora_rank`(허용하는 최대 랭크). 문서는 `max_lora_rank`를 실제 쓰는 최고 랭크로만 설정하라고 한다. 더 크게 잡으면 메모리가 낭비된다.
- **왜 갈아 끼우나**(해석): 고객사·부서·과제마다 전용 미세조정 모델을 따로 띄우면 GPU 메모리가 모델 수만큼 필요하다. 어댑터 방식은 기본 가중치를 공유하고 작은 어댑터만 추가해 한 GPU에서 여러 변형을 서비스한다. 원리는 [PEFT](#peft)와 [다과제 모델 공유](#multi-task-model-sharing).
- **주의**(문서): `lm_head`에 대한 LoRA를 켜면 배포 전체(기본 모델 요청 포함)에서 프롬프트 로그확률 점수 계산이 비활성화된다. 다중 모달 기본 LoRA는 프롬프트당 하나의 어댑터만 적용된다. 이 부분은 문서의 제한 사항 요약이다.
- 이 글의 운영 효과(메모리 절약 수치 등)는 직접 측정하지 않았다.

## 그림으로 보기
```mermaid
flowchart LR
    B["기본 모델(공유)"] --> A1["어댑터 A: 법률"]
    B --> A2["어댑터 B: 고객응대"]
    B --> A3["어댑터 C: 코드"]
    R["요청: model=어댑터 이름"] --> S["어댑터 선택"] --> B
```

```mermaid
flowchart TB
    S1["vllm serve --enable-lora"] --> S2["--lora-modules name=path"] --> S3["/v1/models 에 노출"]
```

## 예시
```
vllm serve BASE_MODEL --enable-lora --lora-modules sql-lora=/path/to/adapter
```
(문서의 옵션 형태를 조합한 예이며 실행하지 않았다.) 요청에서 `"model": "sql-lora"`를 지정.
- 한 서버에 부서별 어댑터를 올려 부서 이름으로 호출.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 어댑터 갈아 끼우기 | 기본 모델 공유 + 어댑터 선택 |
| 모델별 서버 | 모델마다 GPU 메모리 필요 |
| 어댑터 병합(merge) | 어댑터를 가중치에 합쳐 하나의 모델로 |
| [LoRA 핫스왑](#lora-hot-swap) | 서버 재시작 없이 어댑터 추가·제거 |

## 더 읽을거리
- [vLLM LoRA Adapters](https://docs.vllm.ai/en/latest/features/lora.html) — 서빙 옵션과 제한 사항
