# 생성 설정 GenerationConfig

> Hugging Face Transformers에서 텍스트를 만들 때의 옵션(길이·샘플링·빔·종료 등)을 한데 묶어 두는 설정 객체.

## 쉽게 말하면
요리 레시피의 "불 세기, 시간, 간"을 한 장의 카드에 적어 두는 것입니다. 같은 모델이라도 카드(설정)를 바꾸면 결과가 짧거나 길게, 안정적이거나 창의적으로 달라집니다. 카드를 저장해 두면 다른 사람도 똑같이 재현할 수 있습니다.

## 자세히
- `model.generate(...)`는 `GenerationConfig`로 동작을 정합니다. 개별 인자를 직접 넘겨 덮어쓸 수도 있습니다(공식 문서).
- **길이**: `max_new_tokens`(프롬프트를 제외하고 새로 만들 토큰 수 상한, 권장). `max_length`는 호환성용으로 남아 있습니다.
- **디코딩 방식**(문서 표 요약): `num_beams=1, do_sample=False` → 탐욕, `do_sample=True` → 다항 샘플링, `num_beams>1` → 빔 탐색(`do_sample=True`와 합칠 수도 있음).
- **샘플링 조절**: `temperature`(다음 토큰 확률 조절, 미설정 시 기본 1.0), `top_k`, `top_p`(누적 확률 상위 집합만 유지), `min_p`(최대 확률 토큰 대비 최소 확률. 보통 0.01~0.2 범위라고 문서에 소개).
- **반복 억제**: `repetition_penalty`(1.0 = 패널티 없음), `no_repeat_ngram_size`(같은 n-그램은 한 번만).
- **종료**: `eos_token_id`(여러 개 가능), `stop_strings`(해당 문자열 출력 시 종료), 빔 탐색용 `early_stopping`.
- **저장·로드**: 모델 저장소의 `generation_config.json`에 모델별 기본값을 두는데, temperature·top_k·top_p 기본값도 거기서 정해집니다. 사용자 설정이 이를 덮어씁니다.
- **주의**: 충돌하는 조합(샘플링 끈 채 temperature만 지정 등)은 경고가 나옵니다.

## 그림으로 보기
```mermaid
flowchart LR
    M["모델 저장소<br/>generation_config.json"] --> G["GenerationConfig"]
    U["사용자 인자<br/>generate에 직접 전달"] --> G
    G --> L["길이: max_new_tokens"]
    G --> S["샘플링: temperature·top_p"]
    G --> R["반복·종료: 패널티·EOS"]
    L --> O["generate 실행"]
    S --> O
    R --> O
```

```mermaid
flowchart TD
    Q{"num_beams > 1?"} -- "아니오" --> Q2{"do_sample?"}
    Q2 -- "False" --> A["탐욕"]
    Q2 -- "True" --> B["다항 샘플링"]
    Q -- "예" --> Q3{"do_sample?"}
    Q3 -- "False" --> C["빔 탐색"]
    Q3 -- "True" --> D["빔 + 샘플링"]
```

## 예시
```python
from transformers import GenerationConfig
cfg = GenerationConfig(max_new_tokens=100, do_sample=True, temperature=0.7, top_p=0.9)
out = model.generate(**inputs, generation_config=cfg)
```
- 평가·재현이 목적이면 같은 설정을 파일로 저장해 공유한다.
- 교육: "같은 모델인데 왜 답이 다르죠?"의 답 = 설정이 다름.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| GenerationConfig | 생성 시 **옵션 묶음**(Transformers) |
| [생성 종료 조건](#stopping-criteria) | 설정 중 "언제 멈출지" 부분 |
| [temperature 샘플링](#temperature-sampling) | 설정 중 무작위성 조절 값 |
| 모델 설정(config.json) | 모델 구조 정의. 생성 옵션과 별개 |

## 더 읽을거리
- [Generation (Transformers 문서)](https://huggingface.co/docs/transformers/main/en/main_classes/text_generation) — GenerationConfig 파라미터 전체.
- [Generation strategies (Transformers 문서)](https://huggingface.co/docs/transformers/main/en/generation_strategies) — 탐욕·샘플링·빔 비교.
