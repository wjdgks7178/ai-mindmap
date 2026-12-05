# 정확 일치 지표의 함정

> **정확 일치(Exact Match)**는 예측 문자열이 정답 문자열과 *글자 하나까지 같아야* 맞다고 세는 지표다. 대소문자·공백·구두점·관사 같은 표기 차이만으로 점수가 0이 될 수 있어서, 표준 평가는 비교 전에 **정규화**하고 부분 점수를 주는 F1을 함께 쓴다.

## 쉽게 말하면
시험 답이 "파리"인데 학생이 "파리."라고 마침표를 찍거나 "파리 "처럼 공백을 붙이면 기계 채점기는 오답으로 본다. 사람은 같은 답으로 보는데도 말이다. 그래서 채점 전에 "소문자로 바꾸고, 구두점·관사를 지우고, 공백을 정리"하는 전처리를 거친다.

## 자세히
(출처: Hugging Face `evaluate`의 SQuAD 점수 계산 코드를 열어 확인하고 같은 규칙을 이 세션에서 직접 실행해 확인. 2026-12-05.)
- **정규화 순서(코드)**: `white_space_fix(remove_articles(remove_punc(lower(s))))` — 소문자화 → 구두점 제거(`string.punctuation`의 모든 문자) → 관사 `a|an|the` 제거 → 공백 정리.
- **EM(코드)**: 예측과 정답을 *각각 정규화한 뒤* 같은지 비교.
- **F1(코드)**: 정규화 후 토큰으로 나눠 겹치는 토큰 수로 정밀도·재현율을 구하고 조화평균. 겹치는 토큰이 없으면 0.
- **직접 실행한 6쌍**:

| 예측 | 정답 | 원문 그대로 EM | 정규화 EM | F1 |
|---|---|---|---|---|
| The Eiffel Tower | eiffel tower | 0 | 1 | 1.00 |
| Paris. | Paris | 0 | 1 | 1.00 |
| ` paris ` | Paris | 0 | 1 | 1.00 |
| 1,000 people | 1000 people | 0 | 1 | 1.00 |
| Barack Obama | Obama | 0 | 0 | 0.67 |
| the United States | United States of America | 0 | 0 | 0.67 |

  - 원문 그대로 비교한 EM은 **0.0**(6쌍 모두 불일치). 정규화하면 EM **0.67**, 평균 F1 **0.89**. 같은 출력을 평가하는데 지표 정의에 따라 0에서 0.89까지 달라진다.
  - 정규화로도 구제되지 않는 경우(Barack Obama / Obama)는 *의미상 같아도 EM은 0*이고 F1이 부분 점수를 준다.
- **주의점(일반 지식)**: SQuAD식 정규화는 영어 중심이다. 한국어는 조사·띄어쓰기 변이가 많아 별도 규칙이 필요하다. 숫자 쉼표를 제거하므로 "1,000"과 "1000"이 일치하는 부작용도 있다(위 표). 정규화 규칙은 *지표의 일부*이므로 비교할 때 같은 규칙을 써야 한다.
- **LLM 평가에서의 의미(일반 지식)**: 생성형 답은 표현이 다양해 EM이 과소평가한다. 이 경우 LLM 판정이나 사람 검토를 병행한다.

## 그림으로 보기
```mermaid
flowchart LR
  P["예측 'Paris.'"] --> N["소문자 → 구두점 제거 → 관사 제거 → 공백 정리"]
  G["정답 'Paris'"] --> N
  N --> C["같으면 EM=1"]
```
```mermaid
flowchart TD
  M["평가 설계"] --> EM["EM: 엄격, 표기에 민감"]
  M --> F1["F1: 부분 점수, 토큰 겹침"]
  M --> J["LLM·사람 판정: 의미 기준"]
```

## 예시
```python
import re, string
def norm(s):
    s = s.lower()
    s = "".join(ch for ch in s if ch not in set(string.punctuation))
    s = re.sub(r"\b(a|an|the)\b", " ", s)
    return " ".join(s.split())
em = lambda p, g: norm(p) == norm(g)
print(em("The Eiffel Tower", "eiffel tower"))   # True
```

## 헷갈리는 것과 비교
| 지표 | 특징 |
|---|---|
| 정확 일치(원문) | 가장 엄격, 표기 차이에 0점 |
| 정규화 EM | 표기 차이는 허용, 의미 차이는 불허 |
| F1(토큰) | 부분 점수 |
| [라벨 형식 불일치](#label-format-mismatch) | 같은 원리의 형식 문제(분류 라벨) |

## 더 읽을거리
- [Hugging Face evaluate — SQuAD compute_score.py](https://github.com/huggingface/evaluate/blob/main/metrics/squad/compute_score.py) — normalize_answer, EM, F1 구현(열어 확인).
