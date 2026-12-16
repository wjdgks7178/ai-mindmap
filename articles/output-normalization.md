# 출력 정규화

> 모델 출력과 정답을 비교하기 전에 **공백·대소문자·형식**을 같은 모양으로 맞추는 전처리. 사소한 표기 차이로 오답 처리되는 것을 막는다.

## 쉽게 말하면
"Positive"와 " positive\n"는 사람에게는 같은 답인데 컴퓨터는 다른 글자로 본다. 비교 전에 양쪽을 같은 규칙으로 다듬어 두면 "표기 때문에 틀림"이 줄어든다.

## 자세히
- 근거: Anthropic 평가 가이드의 정확 일치 예제는 `model_output.strip().lower() == correct_answer.lower()`로, 앞뒤 공백 제거와 소문자화 후 비교한다(develop-tests 페이지 확인).
- 흔한 정규화 항목(제안): 앞뒤 공백·줄바꿈 제거, 대소문자 통일, 마침표·따옴표·마크다운 기호 제거, 숫자 표기(1,000 ↔ 1000), 날짜 형식 통일, 한국어는 유니코드 정규화(NFC) 후 비교.
- **출력 형식을 먼저 고정**하면 정규화가 덜 필요하다: "positive/negative/neutral 중 한 단어로만 답하라"고 프롬프트에 쓴다.
- **양쪽에 같은 규칙**을 적용하고, 규칙을 코드로 한 곳에 둔다. 규칙이 너무 공격적이면(숫자 단위까지 지우는 등) 오답이 정답으로 바뀔 수 있으니 오탐 사례를 샘플 확인.
- 한계: 정규화는 표기만 맞출 뿐 **의미 동등성**은 못 본다. 의역이 많은 답은 [문자열 포함](#string-match-grading)이나 LLM 채점으로 넘긴다.

```python
def norm(s): return " ".join(s.strip().lower().split())
```

## 그림으로 보기
```mermaid
flowchart LR
  M["모델 출력"] --> N["정규화"]
  G["정답"] --> N
  N --> C["비교"]
  C --> S["점수"]
```
```mermaid
flowchart TD
  F["프롬프트로 형식 고정"] --> L["정규화 부담 감소"]
```

## 예시
- 감정 분류 평가: 출력 " Positive.\n"를 `positive`로 다듬어 정답과 비교.
- 교육 활용: 정규화 전후 점수를 비교해 "표기 오류가 점수의 몇 %였나" 확인.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 출력 정규화 | 비교 전 표기 맞춤 |
| [정확 일치 채점](#exact-match-grading) | 정규화 후 같은지 확인 |
| 데이터 정규화(ML) | 수치 스케일 조정(다른 개념) |
| [입력 정규화 방어](#input-normalization-defense) | 보안용 입력 전처리 |

## 더 읽을거리
- [Create strong empirical evaluations (Anthropic)](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests) — exact match 예제 코드.
