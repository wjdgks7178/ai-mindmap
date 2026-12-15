# 한국어 토큰 효율

> 한국어는 같은 뜻을 담아도 영어보다 **더 많은 토큰**으로 세어지는 경향이 있다. 배수는 토크나이저·측정 방식(글자당/의미당)·모델 버전에 따라 크게 달라서 대략 1.4~2배 범위로 보고되며, 정확한 값은 직접 세어야 한다.

## 쉽게 말하면
한국어는 글자 하나(한글 음절)가 담는 소리 정보가 많아 보이지만, AI의 "조각 사전"은 영어 단어 위주로 만들어진 경우가 많아 한글 음절을 잘게 쪼개는 일이 잦다. 같은 문장이 영어는 5조각이고 한국어는 9조각이면 요금과 컨텍스트 한도가 그만큼 더 쓰인다.

## 자세히
검색으로 찾은 자료는 대부분 제3자 블로그 측정이며 공식 수치가 아니다. 일치하지 않는 수치는 그대로 병기한다.
- **학술 근거**: Petrov 등(arXiv 2305.15425)은 같은 텍스트의 토큰 길이가 언어에 따라 **최대 15배**까지 차이 나고, 다국어 토크나이저에서도 격차가 남으며 비용·지연·컨텍스트 용량에 영향을 준다고 보고한다. (한국어 수치는 초록에 없다.)
- **블로그 측정**(출처가 달라 서로 어긋남):
  - OpenAI o200k 토크나이저: 글자당 영어 약 0.235, 한국어 약 0.408 토큰. 의미 기준으로는 한국어가 영어의 약 1.38배, 일본어 1.34배라는 비교도 있다. Claude 토크나이저에서 한국어는 1.88배로 세 언어 중 가장 비싸다는 측정.
  - 다른 표는 Claude 기준 한국어 100자당 순토큰 106, 영어 32를 제시하고 의미 기준 한국어는 영어의 약 2배라고 한다.
  - 구형 cl100k_base에서는 한국어가 더 나빠 영어 대비 1.82~2.5배였다는 측정이 있다.
  - 한글 음절 단위로 쪼개지는 예: "에이전트"가 4토큰(음절 블록마다 1토큰)이라는 사례.
- **모델 버전 효과**: Anthropic 문서에 따르면 Opus 4.7 이후 모델은 같은 입력에서 이전 모델보다 약 30% 더 많은 토큰을 낸다([토크나이저 변경](#tokenizer-change-impact)). 한 블로그는 일부 모델의 중앙값 대비 배율을 1.13배, 1.40배로 제시한다.
- **측정 방법**: 정확한 값은 쓰려는 모델의 `count_tokens`로 내 실제 한국어 프롬프트를 센다([토큰 카운팅](#count-tokens-limits)). 영어 번역본도 같이 세어 비율을 구한다.
- **실무 반영**: 월 비용·`max_tokens`·컨텍스트 한도 계산에 언어별 비율을 곱한다. 시스템 프롬프트는 영어로 쓰고 사용자 입력만 한국어로 두는 구성이 토큰을 줄일 수 있으나 품질 영향은 따로 시험해야 한다(일반 아이디어, 이번에 확인하지 않음).

## 그림으로 보기
```mermaid
flowchart LR
  K["한국어 문장"] --> T["토크나이저"]
  E["같은 뜻의 영어 문장"] --> T
  T --> KT["토큰 N_k"]
  T --> ET["토큰 N_e"]
  KT --> R["비율 N_k / N_e ≈ 1.4~2 (측정마다 다름)"]
```
```mermaid
flowchart TD
  F["비율에 영향"] --> A["토크나이저 종류"]
  F --> B["모델 세대"]
  F --> C["글자 기준 vs 의미 기준"]
  F --> D["텍스트 내용(전문 용어·숫자)"]
```

## 예시
```python
ko = client.messages.count_tokens(model=M, messages=[{"role":"user","content":ko_text}]).input_tokens
en = client.messages.count_tokens(model=M, messages=[{"role":"user","content":en_text}]).input_tokens
print(ko/en)
```
- 상담 로그 100건(한국어)과 영어 번역본을 세어 평균 비율을 구하고, 월 예상 비용에 반영한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 글자당 토큰 | 글자 수 기준 비율 |
| 의미당 토큰 | 같은 뜻의 번역문끼리 비교한 비율 |
| [언어별 토큰 수](#token-count-by-language) | 언어마다 토큰 수가 다르다는 상위 개념 |
| [언어별 예산 책정](#per-language-budgeting) | 비율을 한도·단가에 반영하는 실무 |

## 더 읽을거리
- [Language Model Tokenizers Introduce Unfairness Between Languages (arXiv 2305.15425)](https://arxiv.org/abs/2305.15425) — 언어 간 토큰 격차.
- [The Non-English Token Tax — Korean Costs 1.4x, Measured](https://jangwook.net/en/blog/en/multilingual-llm-token-tax-experiment/) — 한국어 측정(블로그).
- [Which LLM Is Cheapest for Your Language?](https://synthorai.io/blog/cheapest-llm-by-language/) — Claude 기준 언어별 표(블로그).
