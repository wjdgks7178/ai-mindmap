# 어시스턴트 응답만 학습하기

> 대화 데이터로 미세조정할 때, 사용자·시스템 메시지 토큰은 손실 계산에서 빼고 어시스턴트 응답 토큰에 대해서만 손실을 계산하는 설정. TRL의 `assistant_only_loss=True`.

## 쉽게 말하면
학생에게 문제집을 풀게 할 때 "문제 문장 베끼기"를 채점하지 않고 "답안 쓰기"만 채점하는 것이다. 모델이 사용자 질문을 외우는 데 힘을 쓰지 않고 좋은 답을 쓰는 데 집중하게 한다.

## 자세히
(Hugging Face TRL 문서 「SFT Trainer」 v1.19.0, 2026-12-07 열람. 학습은 실행하지 않았다.)
- **설정(문서)**: 대화형(conversational) 데이터셋에서 `SFTConfig(assistant_only_loss=True)`. 이 설정은 손실을 **어시스턴트 응답에서만** 계산하고 사용자·시스템 메시지는 무시한다. 기본값은 `False`(전체 시퀀스).
- **필수 조건(문서 경고)**: 채팅 템플릿에 `{% generation %}` / `{% endgeneration %}` 키워드가 있어야 한다. Qwen3 같은 알려진 모델은 `assistant_only_loss=True`일 때 TRL이 템플릿을 자동 패치한다. 그 외 모델은 템플릿에 이 키워드가 있는지 직접 확인해야 한다(문서 예: SmolLM3-3B 템플릿). 비전 데이터셋은 `transformers>=5.18.0`과 대화형 언어모델링 데이터셋이 필요하다.
- **손실 계산(문서)**: SFT는 토큰 단위 교차 엔트로피(다음 토큰 예측)이고 패딩 토큰은 ignore index(기본 −100)로 마스킹한다. 라벨은 한 토큰씩 밀어서 만든다. 어시스턴트 전용 손실은 어시스턴트가 아닌 토큰에도 같은 방식(−100)으로 제외하는 효과를 낸다(마스킹 방식은 문서의 `assistant_masks` 설명에서 도출).
- **관련 옵션**: `completion_only_loss`는 프롬프트-완성(prompt-completion) 형식에서 기본적으로 완성 부분만 학습한다(`None`이면 형식에 따라 자동, 프롬프트-완성이면 완성에서 계산). 두 옵션은 함께 쓸 수 있다.
- **왜 중요한가**(해석): 사용자 질문 토큰까지 학습하면 모델이 질문 문체를 생성하는 쪽으로도 갱신돼 응답 품질에 비효율적이다. 반대로 어시스턴트만 학습하면 학습 신호가 응답에 집중된다. 대화 길이 대비 어시스턴트 토큰 비율이 낮은 데이터일수록 차이가 커질 수 있다(가설).
- **LoRA 병행**: 문서 예처럼 `peft_config=LoraConfig()`와 함께 쓸 수 있고, 어댑터 학습에서는 보통 더 높은 학습률(≈1e-4)을 권한다([PEFT](#peft)).

## 그림으로 보기
```mermaid
flowchart LR
    C["대화: system / user / assistant"] --> T["토큰화 + 템플릿"] --> M["assistant 토큰만 손실에 포함<br/>나머지 −100"] --> L["교차 엔트로피 손실"]
```

```mermaid
flowchart TB
    A["assistant_only_loss=True"] --> R["채팅 템플릿에 generation 키워드 필요"]
    R --> Q["Qwen3 등은 자동 패치"]
    R --> O["그 외 모델은 직접 확인"]
```

## 예시
```python
from trl import SFTConfig, SFTTrainer
args = SFTConfig(assistant_only_loss=True)
trainer = SFTTrainer(model="Qwen/Qwen3-0.6B", args=args, train_dataset=ds)  # ds: messages 형식
```
(문서의 설정 줄과 Quick start 형태를 조합한 것으로 실행하지 않았다.)
- 고객 응대 로그로 미세조정할 때 고객 발화는 마스킹하고 상담원 답변만 학습.

## 헷갈리는 것과 비교
| 설정 | 의미 |
|---|---|
| `assistant_only_loss` | 대화형: 어시스턴트 토큰만 손실 |
| `completion_only_loss` | 프롬프트-완성: 완성 토큰만 손실 |
| 기본(둘 다 끔) | 전체 시퀀스 손실 |
| 패딩 마스킹 | 항상 제외(−100) |

## 더 읽을거리
- [TRL SFT Trainer 문서](https://huggingface.co/docs/trl/sft_trainer) — assistant_only_loss와 completion_only_loss
