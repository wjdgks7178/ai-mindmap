# 패딩 마스크

> 패딩 마스크(attention mask)는 길이가 서로 다른 문장을 한 묶음(배치)으로 처리하려고 짧은 문장 뒤(또는 앞)에 채운 **빈 칸(pad 토큰)을 어텐션이 무시하도록 1·0으로 표시한 배열**이다.

## 쉽게 말하면
시험지 크기를 통일하려고 짧은 답안지 아래에 흰 종이를 덧붙였다고 하자. 채점자가 흰 종이까지 읽으면 곤란하니 "여기까지만 읽으세요"라고 표시한다. 그 표시가 패딩 마스크다.

## 자세히
- **왜 필요한가**: GPU는 같은 모양의 행렬을 한꺼번에 계산해야 빠르다. 그래서 가장 긴 문장에 맞춰 나머지에 pad 토큰을 채운다. 이 pad를 실제 단어처럼 읽으면 결과가 오염된다.
- **형태**(Hugging Face): 실제 토큰은 1, 패딩은 0인 `attention_mask`를 토크나이저가 만들어 주고, 어텐션 점수에서 0인 자리를 사실상 −∞로 만들어 softmax 뒤 가중치가 0이 되게 한다(마지막 구현 설명은 일반 지식).
- **패딩 방향**: 토크나이저 기본값 `padding_side="right"`는 인코더 모델엔 맞지만, **디코더 전용 모델로 글을 생성할 때는 왼쪽 패딩**을 써야 한다. LLM은 pad 토큰 뒤에 이어 쓰도록 학습되지 않았기 때문이라고 Hugging Face 생성 튜토리얼이 설명한다. 오른쪽 패딩이면 짧은 프롬프트가 pad로 끝난다.
- **권장**: `generate()`가 추론하게 두지 말고 `attention_mask`를 항상 넘긴다(튜토리얼 권고). 분류 같은 인코더 과제에선 패딩 방향이 큰 문제가 아니다(가이드 설명).
- **미해결 질문**: 마스크를 넘겼는데도 오른쪽 패딩이 결과에 영향을 주는 이유는 포럼에서 논쟁 중이다. 논문 「Silent Tokens, Loud Effects: Padding in LLMs」(arXiv 2510.01238)가 패딩의 영향을 다룬다(본문은 이번에 확인하지 않음).
- 왼쪽 패딩 시에는 위치 번호(position_ids)도 마스크에 맞춰 보정해야 한다는 설명이 있으나 공식 문서로 확인하지 못했다.

## 그림으로 보기
```mermaid
flowchart LR
  A["문장 1: 5토큰"] --> P["가장 긴 길이 8에 맞춰 pad 채움"]
  B["문장 2: 8토큰"] --> P
  P --> M["attention_mask 생성<br/>실제=1, pad=0"]
  M --> T["어텐션이 0인 자리 무시"]
```
```mermaid
flowchart TD
  R["오른쪽 패딩<br/>문장 pad pad pad"] --> R1["생성 시 pad 뒤에서 이어 써야 함"]
  R1 --> R2["품질 저하 위험"]
  L["왼쪽 패딩<br/>pad pad pad 문장"] --> L1["문장 끝에서 바로 이어 씀"]
```

## 예시
```python
tok.padding_side = "left"          # 디코더 생성용
tok.pad_token = tok.eos_token      # pad 토큰이 없을 때 흔한 처방
batch = tok(["안녕", "오늘 날씨가 어때?"], return_tensors="pt", padding=True)
out = model.generate(**batch)      # attention_mask가 함께 전달됨
```
- 챗봇 서버가 여러 사용자의 요청을 묶어 처리할 때 이 설정이 어긋나면 답이 이상해진다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 패딩 마스크 | 빈 칸(pad)을 가림, 배치 처리용 |
| [인과 마스크](#attention-mask) | 미래 토큰을 가림, 생성 모델의 규칙 |
| [양방향 vs 인과](#causal-vs-bidirectional) | 어떤 방향을 볼 수 있느냐의 구조 차이 |
| 패딩 | 길이를 맞추는 행위. 마스크는 그 후처리 |

## 더 읽을거리
- [Generation with LLMs (Hugging Face)](https://huggingface.co/docs/transformers/v4.44.0/en/llm_tutorial) — 왼쪽 패딩과 attention_mask 권고.
- [The effect of padding_side (HF 포럼)](https://discuss.huggingface.co/t/the-effect-of-padding-side/67188) — 패딩 방향 논의.
- [Silent Tokens, Loud Effects: Padding in LLMs](https://arxiv.org/html/2510.01238v1) — 패딩이 결과에 미치는 영향 연구.
