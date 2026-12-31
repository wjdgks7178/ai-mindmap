# Flan-T5

> Google이 T5에 수천 개 과제의 지시문 데이터로 "지시 미세조정(instruction finetuning)"을 한 공개 모델 계열. 처음 보는 지시도 어느 정도 따라 한다.

## 쉽게 말하면
T5가 "문장 이어 쓰기와 빈칸 채우기를 많이 연습한 학생"이라면, Flan-T5는 거기에 "이렇게 시키면 이렇게 답해야 한다"는 수천 종의 연습 문제집을 풀게 한 학생입니다. 그래서 새로운 지시를 받아도 의도에 맞게 답할 확률이 높습니다.

## 자세히
- **논문**: Scaling Instruction-Finetuned Language Models(Chung 외, arXiv 2210.11416, Google, 2022). 과제 수, 모델 크기, 생각 사슬(chain-of-thought) 데이터 세 축으로 지시 미세조정을 확장했습니다. PaLM·T5·U-PaLM 등 여러 모델 계열과 제로샷·퓨샷·CoT 방식, MMLU·BBH 등에서 향상을 보고합니다.
- **핵심 수치**: Flan-PaLM 540B는 1,800개 이상 과제로 미세조정해 기본 PaLM 540B보다 평균 약 9.4% 앞섰고, MMLU 5-shot 75.2%. 공개된 **Flan-T5** 체크포인트는 퓨샷에서 PaLM 62B 같은 훨씬 큰 모델과도 견줄 만하다고 합니다.
- **모델 카드(flan-t5-base)**: T5 base를 1,000개 이상의 추가 과제로 미세조정, 여러 언어 지원(약 0.2B 파라미터), **Apache 2.0** 라이선스. 용도는 제로샷·퓨샷 NLP 연구, 추론, 질의응답, 공정성·안전 연구. 학습 데이터는 부적절한 내용·편향 필터링이 되지 않아 실제 서비스 투입 전 안전성·공정성 평가가 필요합니다.
- **크기**: 여러 크기가 공개돼 있고(small~XXL로 알려짐, 이번에는 base 카드만 확인), 노트북 CPU에서도 base급은 돌려 볼 수 있다.
- **의의**: "지시 미세조정이 범용성과 사용성을 높인다"를 보인 연구로, 오늘의 챗 모델이 지시를 따르는 이유를 이해하는 출발점입니다.

## 그림으로 보기
```mermaid
flowchart LR
    P["사전학습 T5"] --> I["지시 미세조정: 1,800+ 과제 · CoT 데이터"] --> F["Flan-T5"]
    F --> Z["처음 보는 지시도 제로샷으로 수행"]
```

```mermaid
flowchart TD
    A["효과를 키우는 세 축"] --> B["과제 수"]
    A --> C["모델 크기"]
    A --> D["생각 사슬 데이터"]
```

## 예시
```python
from transformers import T5Tokenizer, T5ForConditionalGeneration
tok = T5Tokenizer.from_pretrained("google/flan-t5-base")
m = T5ForConditionalGeneration.from_pretrained("google/flan-t5-base")
ids = tok("Translate to German: My name is Arthur", return_tensors="pt").input_ids
print(tok.decode(m.generate(ids)[0], skip_special_tokens=True))
```
- 교육: 같은 크기의 일반 T5와 Flan-T5에 같은 지시를 줘 비교하면 "지시 미세조정이 한 일"이 직접 보인다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| Flan-T5 | T5 + 지시 미세조정(공개, Apache 2.0) |
| T5 | 사전학습 + 과제별 미세조정 필요 |
| Flan-PaLM | 같은 방법을 PaLM에 적용한 비공개 모델 |
| [decaNLP/MQAN](#decanlp) | 같은 철학의 소규모 선구 연구 |

## 더 읽을거리
- [Scaling Instruction-Finetuned Language Models (arXiv 2210.11416)](https://arxiv.org/abs/2210.11416) — 지시 미세조정 확장 연구.
- [google/flan-t5-base (Hugging Face)](https://huggingface.co/google/flan-t5-base) — 모델 카드·사용 예.
