# PEFT

> Parameter-Efficient Fine-Tuning. 거대 모델의 가중치 대부분을 고정하고 아주 적은 수의 (추가) 매개변수만 학습해 새 과제에 맞추는 방법들의 총칭. 동명의 Hugging Face 라이브러리도 있다.

## 쉽게 말하면
수천 쪽 백과사전을 통째로 다시 쓰지 않고, 필요한 쪽에 메모지만 붙여 내용을 바꾸는 방식이다. 메모지만 저장하면 되니 저장·학습 비용이 크게 줄고, 같은 백과사전에 메모지를 갈아 끼워 여러 용도로 쓴다.

## 자세히
- **라이브러리**(Hugging Face PEFT 문서): 대형 사전학습 모델을 전체를 미세조정하지 않고 적응시키는 라이브러리. 소수의 (추가) 매개변수만 학습해 계산·저장 비용을 크게 줄이면서 전체 미세조정과 견줄 만한 성능을 낸다고 설명한다. Transformers·Diffusers·Accelerate와 통합되어 소비자용 하드웨어에서 LLM 학습·저장이 가능하다는 것이 취지다.
- **방법 계열**(일반적 설명): ① 어댑터 계열 — [Houlsby 어댑터](#houlsby-adapters), LoRA 및 변형(rsLoRA·DoRA·LoftQ 등), ② 프롬프트 계열 — prompt tuning·prefix tuning·P-tuning, ③ 스케일 벡터 — IA3.
- **LoRA 한 줄**(HF 문서): 사전학습 가중치를 고정하고, 가중치 변화량 ΔW를 근사하는 작은 저랭크 행렬 두 개만 학습한다. DoRA는 변화량을 크기·방향 성분으로 분해, LoftQ는 양자화 모델 학습 시 양자화 오차를 줄이도록 초기화한다.
- **서베이**(Han 등, arXiv 2303.15647): 2019년 초~2024년 중반의 50편 이상을 분류하고, 11B 매개변수까지의 모델에서 15가지 PEFT 방법을 직접 비교했다. 원 논문에서 강한 LoRA 기준선을 이겼던 일부 방법이, 하이퍼파라미터 튜닝이 제한되고 몇 에폭만 학습하는 자원 제약 환경에서는 고전했다고 보고한다.
- 선택 기준(해석): 일단 LoRA로 시작하고, 메모리가 모자라면 양자화 결합(QLoRA 계열)을 고려한다.

## 그림으로 보기
```mermaid
flowchart TB
    P["PEFT"] --> A["어댑터 계열<br/>Houlsby, LoRA, DoRA"]
    P --> B["프롬프트 계열<br/>prompt·prefix tuning"]
    P --> C["스케일 벡터<br/>IA3"]
```

```mermaid
flowchart LR
    W["고정된 기본 모델"] --> M["+ 작은 학습 모듈"] --> O["과제용 모델"]
    M --> S["모듈만 저장·교체"]
```

## 예시
- `pip install peft` 후 `LoraConfig(r=8, lora_alpha=16)`로 모델을 감싸 학습(일반적 사용 예).
- 한 기본 모델에 고객사별 어댑터를 따로 저장해 요청에 따라 교체.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 전체 미세조정 | 모든 가중치 갱신 |
| PEFT | 일부(추가) 매개변수만 갱신 |
| [Houlsby 어댑터](#houlsby-adapters) | PEFT의 초기 구체 방법 |
| RAG | 모델을 바꾸지 않고 외부 지식 주입 |

## 더 읽을거리
- [Hugging Face PEFT 문서](https://huggingface.co/docs/peft/index) — 라이브러리 개요
- [PEFT 어댑터 개념 가이드](https://huggingface.co/docs/peft/en/conceptual_guides/adapter) — LoRA와 변형 목록
- [Scaling Down to Scale Up (Han 등)](https://arxiv.org/abs/2303.15647) — 서베이와 15개 방법 비교
