# WordPiece의 병합 점수

> WordPiece는 BPE처럼 쌍을 합쳐 어휘를 만들되, 가장 자주 나오는 쌍이 아니라 "쌍의 빈도 ÷ (앞 조각 빈도 × 뒤 조각 빈도)" 점수가 가장 높은 쌍을 합친다.

## 쉽게 말하면
BPE는 "같이 가장 자주 보이는 짝"을 붙이고, WordPiece는 "따로 보이는 것보다 같이 보일 때가 유독 많은 짝"을 붙인다. 원래 흔한 글자들끼리 같이 있는 것은 놀랍지 않으니 점수를 깎아 주는 셈이다.

## 자세히
(Hugging Face LLM 코스 기준)
- **초기 분할**: 단어를 글자로 쪼개고 첫 글자를 뺀 나머지 글자에 `##`를 붙인다. "word" → `w ##o ##r ##d`.
- **점수식**: score = freq(쌍) / (freq(첫 조각) × freq(둘째 조각)). 부분이 각각 드문 쌍이 높은 점수를 받는다.
- **예**(코퍼스: hug 10, pug 5, pun 12, bun 4, hugs 5): `("##u","##g")`는 20번 나오지만 "##u"가 매우 흔해 점수가 1/36. `("##g","##s")`는 1/20이라 먼저 `##gs`로 합쳐진다. 이후 `("h","##u")`→`hu`, `hug` 순.
- **규칙 저장**: BPE와 달리 순서 있는 병합 규칙이 아니라 최종 어휘만 저장한다.
- **토큰화**: 단어에서 어휘에 있는 **가장 긴 접두사**를 떼고 나머지에 `##`를 붙여 반복. "hugs"→`["hug","##s"]`(BPE는 `["hu","##gs"]`), "bugs"→`["b","##u","##gs"]`. 중간에 맞는 접두사가 없으면 단어 전체가 `["[UNK]"]`가 된다("bum"→`[UNK]`). BPE는 모르는 글자만 UNK로 표시한다.
- **유래**: 구글 번역 논문(arXiv 1609.08144)은 희귀 단어 문제를 wordpiece라는 부분 단어 단위로 나눠 어휘를 제한하면서 글자 수준 유연성과 단어 수준 효율의 균형을 잡는다고 설명한다. BERT 계열 모델이 이 방식을 쓰는 것으로 알려져 있다(일반 지식).
- 이 문서의 점수식은 코스 설명이며 구글 내부 구현의 세부와 다를 수 있다(주의).

## 그림으로 보기
```mermaid
flowchart LR
    P["쌍 (A, B)"] --> S["점수 = 쌍 빈도 / (A 빈도 × B 빈도)"]
    S --> M["최고 점수 쌍을 합침"]
    M --> V["어휘에 추가 → 반복"]
```
```mermaid
flowchart TD
    W["hugs"] --> L["가장 긴 접두사: hug"]
    L --> R["나머지: ##s"]
    R --> T["hug + ##s"]
```

## 예시
```python
from transformers import AutoTokenizer
tok = AutoTokenizer.from_pretrained("bert-base-uncased")
print(tok.tokenize("unaffable"))  # ['una', '##ffa', '##ble'] 와 같이 ## 조각으로 나뉨
```
(출력은 모델 어휘에 따라 달라진다.) BERT류 토크나이저가 출력하는 `##` 표시가 WordPiece의 흔적이다.

## 헷갈리는 것과 비교
| 개념 | BPE | WordPiece |
|---|---|---|
| 병합 기준 | 쌍의 빈도 | 쌍 빈도 / 부분 빈도 곱 |
| 저장 | 병합 규칙 | 어휘만 |
| 토큰화 | 규칙을 순서대로 적용 | 가장 긴 접두사 일치 |
| 미지 문자 | 그 글자만 UNK | 단어 전체 UNK |
| [단어 vs 서브워드](#word-vs-subword-vocab) | 개념 설명 | — |

## 더 읽을거리
- [Hugging Face LLM Course: WordPiece](https://huggingface.co/learn/llm-course/chapter6/6) — 점수식과 예제.
- [Google's Neural Machine Translation System (arXiv 1609.08144)](https://arxiv.org/abs/1609.08144) — wordpiece 도입 배경.
