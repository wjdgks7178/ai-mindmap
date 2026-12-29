# BERT의 ## 표기

> BERT의 WordPiece 토크나이저는 단어를 조각으로 쪼갤 때, **단어의 첫 조각은 그대로, 이어지는 조각은 앞에 `##`를 붙여** 표시한다. `##`는 "앞 조각에 붙는 이어지는 조각"이라는 표시일 뿐이고, 단어 시작의 `ing`와 중간·끝의 `##ing`는 **서로 다른 토큰**이다.

## 쉽게 말하면
레고 설명서에서 "맨 앞 블록"은 그냥 번호로, "앞 블록에 이어 붙이는 블록"은 번호 앞에 화살표를 붙여 구분하는 것과 같다. 같은 모양이라도 단어를 시작하는 조각인지 이어 붙는 조각인지가 다르게 취급된다. 사람이 읽을 때는 `##`를 떼고 이어 붙이면 원래 단어가 된다.

## 자세히
(확인: 이 루틴에서 `transformers` 라이브러리로 `bert-base-uncased` 토크나이저를 직접 내려받아 실행. 다른 모델(한국어 전용 BERT 등)은 어휘가 다르다. 2026-12-29.)
- **직접 실행 결과(어휘 30,522개)**:

| 입력 | 토큰 |
|---|---|
| unbelievable | `unbelievable` (한 조각) |
| playing | `playing` (한 조각) |
| tokenization | `token`, `##ization` |
| embeddings | `em`, `##bed`, `##ding`, `##s` |
| ChatGPT | `chat`, `##gp`, `##t` |
| antidisestablishmentarianism | `anti`, `##dis`, `##est`, `##ab`, `##lish`, `##ment`, `##arian`, `##ism` |
| 한국어 | `ᄒ`, `##ᅡ`, `##ᆫ`, `##ᄀ`, `##ᅮ`, `##ᆨ`, `##ᄋ`, `##ᅥ`… (자모로 분해) |

- **`##`의 의미**: 단어 **중간·끝** 조각 표시. 어휘 30,522개 중 `##`로 시작하는 토큰이 **5,828개**다. `ing`(id 13749)와 `##ing`(id 2075)는 **둘 다 어휘에 있으며 다른 ID**다. `singing`은 한 조각으로 처리되고 단어 `ing`는 `ing` 한 조각이다.
- **복원**: `convert_tokens_to_string`은 `##`를 떼어 앞 조각에 붙여 `tokenization of unaffable words`로 되돌린다. 문장 `Tokenization of unaffable words`는 `token ##ization of una ##ffa ##ble words`가 되고 `unaffable`은 `una ##ffa ##ble`로 쪼개진다(어휘에 없는 단어는 조각으로 분해).
- **어휘 밖 단어의 대응**: 희귀어는 의미 단위가 아니라 통계적으로 자주 나온 조각으로 쪼개진다(`ChatGPT` → `chat ##gp ##t`). 조각이 사람이 보기에 의미 단위가 아닐 수 있다.
- **영어 중심 어휘의 한계**: 영어 어휘 BERT에 한국어를 넣으면 한글이 **자모 단위로 분해**돼 토큰이 많아지고 의미를 담기 어렵다. 한국어를 다루려면 다국어 또는 한국어 전용 어휘를 쓰는 모델이 필요하다(실행 결과에서 본 사실, 어떤 모델이 적합한지는 별도 확인).
- **관련**: 조각을 정하는 방식은 빈도 대신 학습 데이터 우도(likelihood)가 가장 커지게 합치는 WordPiece 알고리즘이다([WordPiece 우도 병합](#wordpiece-likelihood-merge)).

## 그림으로 보기
```mermaid
flowchart LR
  W["tokenization"] --> A["token  (단어 시작 조각)"]
  W --> B["##ization  (이어지는 조각)"]
  A --> R["복원: ## 제거 후 이어 붙임"]
  B --> R
  R --> W2["tokenization"]
```
```mermaid
flowchart TD
  V["어휘 30,522개"] --> S["단어 시작 조각: ing"]
  V --> C["이어지는 조각: ##ing (5,828개가 ##)"]
  S --> D["서로 다른 토큰 ID: 13749 vs 2075"]
  C --> D
```

## 예시
```python
from transformers import AutoTokenizer
t = AutoTokenizer.from_pretrained("bert-base-uncased")
t.tokenize("embeddings")   # ['em', '##bed', '##ding', '##s']
t.convert_tokens_to_string(['token', '##ization'])   # 'tokenization'
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| `ing` | 단어를 시작하는 조각 |
| `##ing` | 앞 조각에 이어지는 조각 |
| SentencePiece의 `▁` | 단어 시작 표시를 접두 기호로 하는 다른 방식(다른 모델 계열) |
| BPE의 `Ġ` | GPT 계열 바이트 수준 BPE의 공백 표기 |
| [WordPiece 우도 병합](#wordpiece-likelihood-merge) | 조각을 정하는 학습 알고리즘 |

## 더 읽을거리
- [Hugging Face Tokenizers 문서](https://huggingface.co/docs/transformers/tokenizer_summary) — WordPiece 설명(열지 않음, 동작은 직접 실행으로 확인).
