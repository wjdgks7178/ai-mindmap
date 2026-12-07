# logprob로 분류 확신도 얻기

> LLM에게 정해진 라벨 하나로 답하게 하고, 그 첫 토큰의 로그 확률을 exp로 확률로 바꿔 "확신도"로 쓰는 방법. 확신도가 낮은 건 사람 검토로 넘기는 식의 임계값 운영이 가능하다.

## 쉽게 말하면
분류 담당자가 "이건 기술 뉴스입니다"라고만 답하는 대신 "기술 뉴스일 가능성 99%"라고 말해 준다면, 80% 아래인 것만 사람이 다시 보면 된다. logprob는 모델이 그 답에 얼마나 자신 있었는지를 숫자로 꺼내 주는 장치다.

## 자세히
(OpenAI Cookbook 「Using logprobs」를 읽고 정리, 변환은 직접 계산, 임계값 효과는 로지스틱 회귀 분류기로 대리 실험. 이 실행에서는 LLM API를 호출하지 않았다)
- **방법(Cookbook)**: `logprobs=True`와 `top_logprobs`(예제는 2)를 켜 후보 토큰과 로그 확률을 보고, `np.exp(logprob)*100`으로 퍼센트로 바꾼다. 확신도 임계값을 정해 낮은 항목은 수동 검토로 보낼 수 있다.
- **Cookbook 예**: gpt-4o-mini가 뚜렷한 기술·정치 헤드라인에는 거의 100%, 테니스와 오케스트라가 섞인 헤드라인에는 Art를 약 97.23%, Sports를 약 1.39%로 줬다. 내 환산 확인: logprob −0.028 → 97.24%, −4.28 → 1.38%.
- **검색 증강 QA**: `has_sufficient_context_for_answer`(참/거짓)의 확률을 확신도로 쓴다. 문서는 Dickens 질문이 False 99.14%, Babbage 질문이 True 99.59%라고 보고한다.
- **자동완성**: 다음 토큰 확률이 0.95보다 높으면 제안, 0.60 미만이면 낮은 확신으로 본다("My least favorite TV" 다음 "show"가 약 56%).
- **Cookbook의 주의**: 확신도는 분류에 대한 확신이지 정답 여부가 아니다. 높은 확신이 정확성을 보장하지 않는다. 임계값은 작업별 평가로 검증해야 한다. 보정(calibration)은 자세히 다루지 않는다. 이 레시피는 보관(archived)되어 오래된 모델·API를 참조할 수 있다고 명시한다.
- **대리 실험(LLM 아님)**: 20 newsgroups 4범주에 TF-IDF+로지스틱 회귀를 쓰고 최대 확률을 확신도로 삼았다. 전체 정확도 0.772. 임계값 0.5에서 응답 비율(커버리지) 0.74·응답 정확도 0.862, 0.7에서 0.51·0.926, 0.9에서 0.22·0.976. 확신도가 높은 것만 답하면 정확해지는 대신 처리량이 줄어드는 교환이 보인다. 확신도 구간별로는 0.9 이상 구간의 실제 정확도가 0.98, 0.25~0.5 구간은 확신도 평균 0.40에 정확도 0.52로 이 분류기는 오히려 소극적이었다. 확신도와 정확도가 같지 않다는 점은 [확률 보정](#probability-calibration)에서 다룬다.
- **해석**: LLM의 logprob 확신도도 모델·프롬프트마다 분포가 다르므로, 라벨 있는 소규모 검증 세트로 임계값을 직접 정해야 한다.

## 그림으로 보기
```mermaid
flowchart LR
    P["프롬프트: 라벨 하나만 답"] --> L["첫 토큰 logprob"] --> E["exp → 확률"] --> T{"임계값 이상?"}
    T -->|"예"| A["자동 처리"]
    T -->|"아니오"| H["사람 검토"]
```

```mermaid
flowchart TB
    C0["임계값 0.5: 커버 74% · 정확 86%"] --> C1["0.7: 51% · 93%"] --> C2["0.9: 22% · 98%"]
```

## 예시
```python
tok = resp.choices[0].logprobs.content[0]
conf = math.exp(tok.logprob)          # 선택된 라벨의 확률
alts = {t.token: math.exp(t.logprob) for t in tok.top_logprobs}
```
고객 문의 분류에서 conf≥0.85면 자동 라우팅, 아니면 상담원 큐로 보낸다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [logprobs 옵션](#logprobs-api) | 값을 얻는 API 기능 |
| [확률 보정](#probability-calibration) | 확신도가 실제 정확도와 맞는지 점검·교정 |
| LLM이 말하는 "확신도" | 모델이 글로 적은 수치. logprob는 생성 확률에서 나온 값 |

## 더 읽을거리
- [OpenAI Cookbook: Using logprobs](https://developers.openai.com/cookbook/examples/using_logprobs) — 분류 확신도, RAG 평가, 자동완성 임계값(보관된 레시피)
