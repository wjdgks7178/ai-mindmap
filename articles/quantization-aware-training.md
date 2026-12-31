# 양자화 인식 학습 (QAT)

> 학습(또는 미세조정) 중에 "나중에 낮은 비트로 양자화될 것"을 미리 시뮬레이션해서, 모델이 양자화 오차에 적응하게 만드는 기법. 다 만든 모델을 나중에 줄이는 사후 양자화(PTQ)보다 정확도 손실이 적다.

## 쉽게 말하면
시험 과목이 "굵은 펜으로만 답안 작성"이라는 걸 알면, 처음부터 굵은 펜으로 연습해 두는 것이다. 가는 펜으로만 연습하다 시험장에서 굵은 펜을 쓰면(PTQ) 답이 뭉개지지만, 굵은 펜으로 연습한(QAT) 학생은 덜 흔들린다.

## 자세히
(출처: PyTorch 공식 블로그 "Quantization-Aware Training for LLMs with PyTorch"(2024-11-12) 열람. 수치는 Meta·PyTorch 팀의 Llama 실험 보고다.)
- **가짜 양자화(fake quantize)**: 학습 중 값을 `round`·`clamp`로 낮은 비트 격자에 맞췄다가 다시 부동소수점으로 되돌린다. 값은 float로 유지하되 오차는 실제 양자화처럼 생긴다. 아래 그림 참조.
- **직선 통과 추정기(STE)**: 반올림은 미분이 안 되므로 역전파에서는 반올림을 건너뛰고 기울기를 그대로 통과시킨다. 그래서 기울기가 "나중에 양자화된다는 사실"을 알고 가중치를 조정한다.
- **절차**: `prepare`(선형 층에 fake quantize 삽입) → 일반 학습 루프 → `convert`(진짜 양자화로 교체). 결과 모델은 같은 설정의 PTQ 모델과 구조가 같아 기존 커널·백엔드를 그대로 쓴다. torchao·torchtune에서 지원.
- **효과(블로그 수치)**: Llama3-8B에서 int8 동적 활성값 + int4 가중치(8da4w) 설정으로 hellaswag 정확도 하락의 최대 96%, wikitext 퍼플렉서티 악화의 68%를 PTQ 대비 회복. XNNPACK으로 내려 휴대폰(Galaxy S22)에서 실행해도 PTQ 대비 퍼플렉서티 16.8% 낮고 모델 크기·속도는 같았다(word perplexity 23.316 → 19.403).
- **저비트에서 더 중요**: 2비트 가중치 PTQ는 퍼플렉서티가 603,336으로 폭발했고, 민감한 앞 3·뒤 2층을 제외하면 6,766, 거기에 QAT를 더하면 약 30까지 내려갔다.
- **비용**: QAT 미세조정은 일반 전체 미세조정보다 약 34% 느렸고(546→360 tok/s), GPU당 메모리가 약 2.35GB 늘었다. 처음 1,000 스텝은 fake quantize를 끄는 편이 결과가 좋았다.
- **구분**: 학습 중 실제로 낮은 비트로 연산하는 양자화 학습(quantized training)은 8비트까지 성공 사례가 있고, QAT는 더 낮은 비트에도 쓰인다고 블로그가 설명한다.

## 그림으로 보기
```mermaid
flowchart LR
    W["float 가중치"] --> Q["fake quantize<br/>반올림 후 복원"] --> F["순전파 · 손실 계산"]
    F --> G["역전파<br/>STE로 기울기 통과"] --> W
```

```mermaid
flowchart TD
    A["학습 완료 모델"] --> P["PTQ: 바로 양자화"] --> P2["정확도 하락 큼"]
    B["학습 중 fake quantize"] --> C["convert로 진짜 양자화"] --> C2["하락 작음 · 구조 동일"]
```

## 예시
- 직접 계산: 값 [0.12, −0.5, 0.93, 0.31]을 int8(스케일 1/127)로 바꿨다 되돌리면 최대 오차가 약 0.0039다. QAT는 이 오차를 손실 계산에 포함시켜 가중치가 오차에 덜 민감하게 만든다.
- 코드 흐름: `model = qat_quantizer.prepare(model)` → 학습 → `model = qat_quantizer.convert(model)`.
- 교육: PTQ와 QAT를 "완성 후 압축 vs 처음부터 적응"으로 비교해 보게 한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| QAT | 학습·미세조정 중 양자화 오차를 시뮬레이션, 품질 높음, 시간·메모리 더 듦 |
| 사후 양자화(PTQ) | 학습 후 바로 변환, 빠르고 간단, 저비트에서 품질 하락 큼 |
| [양자화](#quantization) | 상위 개념 |
| 양자화 학습 | 학습 연산 자체를 낮은 비트로 수행 |
| [FP8 형식](#fp8-format) | 낮은 비트 부동소수점 형식, QAT·PTQ와 별개의 형식 선택 |

## 더 읽을거리
- [Quantization-Aware Training for LLMs with PyTorch](https://pytorch.org/blog/quantization-aware-training/) — fake quantize·STE·Llama3 결과·오버헤드(2024-11-12).
- [Edge TPU (이 지도)](#edge-tpu) — 8비트 기기용 모델에서 QAT가 권장되는 맥락.
