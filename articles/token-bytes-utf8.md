# 토큰과 UTF-8 바이트

> 최신 LLM의 토크나이저는 글자가 아니라 UTF-8 바이트 위에서 동작하는 바이트 수준 BPE라서 어떤 글자든 표현할 수 있지만, 한 글자가 여러 토큰에 걸쳐 쪼개지기도 한다. API가 토큰과 함께 `bytes`를 돌려주는 이유다.

## 쉽게 말하면
영어 알파벳은 한 글자가 1바이트지만 한글은 3바이트, 이모지는 4바이트다. 토크나이저가 바이트 덩어리를 기준으로 끊으면 한 글자(3바이트)가 도중에 "ec 95 | 88"처럼 두 토큰으로 잘릴 수 있다. 책을 낱글자 대신 바이트로 조각내 놓은 셈이다.

## 자세히
(Wikipedia 「Byte pair encoding」를 읽고 정리, 토큰 분할은 tiktoken(cl100k_base)으로 직접 확인)
- **바이트 수준 BPE(위키)**: 텍스트를 UTF-8로 바꿔 바이트 스트림으로 본다. 그래서 UTF-8로 인코딩되는 모든 텍스트를 BPE로 표현할 수 있고, 글자 단위 어휘처럼 인식 못하는 글자를 위한 UNK 기호가 필요 없다. GPT 계열(GPT-2 포함)과 RoBERTa, BART, DeBERTa가 이 방식을 쓴다. GPT-3.5·GPT-4의 어휘는 100,258개(BPE 100,000 + 특수 토큰 258)라고 위키에 적혀 있다. 위키는 한 글자가 여러 토큰으로 쪼개지는 문제는 다루지 않는다.
- **직접 확인(tiktoken `cl100k_base`, 어휘 크기 `n_vocab`=100,277로 표시)**: `hello` 5글자는 토큰 1개. `한`은 3바이트가 토큰 1개(`\xed\x95\x9c`). `안녕하세요`는 15바이트가 토큰 5개이고 `안`(`ec 95 88`)이 `b'\xec\x95'`와 `b'\x88'`로 **두 토큰에 쪼개졌다**. 이모지 `🙂`(4바이트)는 `f0 9f`와 `99 82` 두 토큰.
- **디코딩 함정**: `안녕`을 인코딩한 토큰 4개를 하나씩 `decode`하면 전부 깨진 글자(�)가 나온다. 토큰을 모두 이어서 디코딩해야 `안녕`이 복원된다. 스트리밍 출력에서 토큰 하나씩 출력하면 한글·이모지가 깨져 보일 수 있는 이유다.
- **API의 `bytes` 필드**: [logprobs 옵션](#logprobs-api)의 응답은 토큰마다 `token`, `logprob`, `bytes`를 준다. 문서는 `bytes`가 UTF-8 바이트 값이며 여러 토큰에 걸친 문자를 합칠 때 쓸 수 있고 null일 수도 있다고 설명한다.
- **비용 영향(내 측정)**: `Hello world` 11자 → 2토큰, `The quick brown fox` 19자 → 4토큰인데, `안녕하세요 반갑습니다` 11자 → 9토큰이다. 같은 글자 수여도 한국어는 토큰이 더 많이 든다(이 토크나이저에서의 결과이며 모델마다 다르다).

## 그림으로 보기
```mermaid
flowchart LR
    T["안"] --> U["UTF-8: ec 95 88 (3바이트)"] --> B["BPE 토큰: ec 95 | 88"]
    B --> D["토큰 하나만 디코딩하면 � 깨짐"]
```

```mermaid
flowchart TB
    S["모든 텍스트"] --> UT["UTF-8 바이트열"] --> BPE["바이트 수준 BPE 병합"] --> TK["토큰 ID 목록"]
    TK --> R["전부 이어 디코딩하면 원문 복원"]
```

## 예시
```python
import tiktoken
enc = tiktoken.get_encoding("cl100k_base")
ids = enc.encode("안녕")
print([enc.decode_single_token_bytes(i) for i in ids])
print(enc.decode(ids))   # 전체를 이어야 정상
```
logprob 응답을 글자 단위로 시각화할 때는 `bytes`를 이어 붙여 글자 경계를 맞춘다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 글자 수 | 사람이 세는 단위. 토큰·바이트와 일치하지 않는다 |
| [토큰화와 퍼플렉서티](#tokenization-effect-on-perplexity) | 토큰 단위가 지표에 주는 영향 |
| 유니코드 코드포인트 | 글자 번호. UTF-8 바이트는 그 인코딩 결과 |

## 더 읽을거리
- [Wikipedia: Byte pair encoding](https://en.wikipedia.org/wiki/Byte_pair_encoding) — 바이트 수준 BPE, 어휘 크기
