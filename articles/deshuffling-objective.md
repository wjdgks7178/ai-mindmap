# deshuffling 목표

> 토큰 순서를 섞은 문장을 입력으로 주고, 원래 순서의 문장을 복원하게 하는 사전학습 목표.

## 쉽게 말하면
단어 카드를 뒤죽박죽 섞어 놓고 "원래 문장으로 맞춰 보세요"라고 하는 낱말 퍼즐입니다. 문법과 어순을 알아야 풀 수 있어서 언어 구조를 익히게 됩니다.

## 자세히
(T5 논문 3.3.1절과 표 3·4, PDF 본문 확인)
- **정의**: 토큰 시퀀스를 섞은 것을 입력으로, 원래의 비섞인 시퀀스를 타깃으로 삼습니다. 잡음 제거 순차 오토인코더에서 쓰인 기본 목표로 소개됩니다(Liu 외, 2019).
- **예**(논문 표 3): 입력 `party me for your to . last fun you inviting week Thank` → 타깃은 원문 `Thank you for inviting me to your party last week .`.
- **성능 비교**(표 4): 세 가지 상이한 목표의 결과
  | 목표 | GLUE | CNNDM | SQuAD | SGLUE |
  |---|---|---|---|---|
  | Prefix LM | 80.69 | 18.94 | 77.99 | 65.27 |
  | BERT 스타일 | 82.96 | 19.17 | 80.65 | 69.85 |
  | Deshuffling | 73.17 | 18.59 | 67.61 | 58.47 |
  논문은 BERT 스타일이 가장 좋았고 deshuffling은 prefix LM·BERT 스타일보다 **상당히 나빴다**고 결론짓습니다.
- **해석**: 섞인 입력 전체를 재배열하는 것은 이해에 필요한 신호에 비해 어렵거나 비효율적이며 다운스트림 과제와도 거리가 있다고 볼 수 있습니다(해석, 논문의 추정은 확인하지 못했다).
- **위치**: [디노이징 목표](#denoising-objective)의 한 변형이며, 최종 T5는 [스팬 오염](#span-corruption)을 택했습니다.

## 그림으로 보기
```mermaid
flowchart LR
    O["원문"] --> S["토큰 섞기"] --> I["입력: 뒤죽박죽"] --> M["모델"] --> T["타깃: 원래 순서 복원"]
```

```mermaid
flowchart TD
    A["Deshuffling GLUE 73.17"] --> B["Prefix LM 80.69"] --> C["BERT 스타일 82.96"]
```

## 예시
- 입력 "week Thank you inviting ..."을 보고 "Thank you for inviting me ..."로 복원.
- 교육: 사전학습 목표(퍼즐 종류)가 달라지면 학습 결과가 달라진다는 점을 표로 보여 주는 사례.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| deshuffling | 순서 복원 퍼즐 |
| [스팬 오염](#span-corruption) | 가린 구간 복원 |
| [접두어 언어 모델링](#prefix-language-modeling) | 앞부분을 보고 뒷부분을 이어 쓰기 |
| [BERT 스타일](#masked-language-model) | 토큰을 가리고 원문 전체 복원 |

## 더 읽을거리
- [Exploring the Limits of Transfer Learning (arXiv 1910.10683)](https://arxiv.org/abs/1910.10683) — 3.3.1절과 표 3·4.
