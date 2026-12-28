# 샘플링 파라미터는 하나씩

> temperature와 top_p는 둘 다 "다음 단어를 얼마나 무작위로 뽑을지"를 조절하므로 **한 번에 하나만 바꾸는 것**이 원칙이다. 일부 Claude 모델 API는 둘을 함께 보내면 400 오류를 낸다.

## 쉽게 말하면
요리에서 불 세기와 조리 시간을 동시에 바꾸면 맛이 달라진 원인을 알 수 없다. 샘플링도 같다. 두 다이얼이 같은 효과(무작위성)를 건드려서 하나만 돌려 봐야 영향이 보인다.

## 자세히
- **각각의 역할(Hugging Face 글, 직접 읽음)**: temperature는 확률 분포를 뾰족하게/평평하게 만든 뒤 뽑는다(0에 가까우면 그리디와 같아짐). top-K는 가장 확률 높은 K개로 제한(고정 K는 문맥에 안 맞음). top-p(핵 샘플링)는 누적 확률이 p를 넘는 최소 집합에서 뽑아 분포에 맞게 크기가 변한다. 둘을 같이 쓸 수 있다는 서술도 있다.
- **API 제약(검색 결과와 inspect_ai 이슈 #5714, 직접 읽음)**
  - 오류 문구: `temperature and top_p cannot both be specified for this model. Please use only one.`
  - Claude 4.0~4.6 계열에서 둘을 함께 보내면 400. Haiku 4.5·Sonnet 4.5·Opus 4.5·Sonnet 4.6·Opus 4.6을 1토큰 호출로 시험하면 **둘 다 지정 시 400, 하나씩이면 200**이었다. `top_p=1.0`과 temperature 조합도 실패했고 top_k는 어느 쪽과도 문제없었다. Claude 3.7은 실패하지 않은 대조군.
  - 그 이슈 작성자 말로 Claude 4.7 이상은 샘플링 파라미터를 아예 받지 않는다(이슈 글 인용, 공식 문서로는 확인 못 함). 검색에는 "sonnet-5는 temperature 단독도 거부" 같은 상충하는 주장도 있어 공식 문서·모델별 설명을 확인해야 한다.
  - 해당 도구(inspect_ai)는 결국 모든 Anthropic 모델에서 temperature·top_p·top_k를 보내지 않도록 바꿨다(0.3.283, PR #6003).
- **원인 흔한 곳**: 서드파티 도구가 `top_p`를 기본으로 붙여 보낸다. 해결은 하나만 보내기.
- **실무 원칙**: ① 하나를 골라 바꾸고 나머지는 기본 ② 효과는 같은 프롬프트를 여러 번 돌려 비교([반복 호출로 편차 보기](#sampling-repeat-test)) ③ 모델·API 버전마다 지원 여부가 달라 오류를 보고 확인.

## 그림으로 보기
```mermaid
flowchart TB
  P["다음 단어 확률"] --> T["temperature<br/>분포 모양 조절"]
  P --> K["top-p<br/>후보 집합 자르기"]
  T & K --> R["무작위성에 겹치는 효과"]
  R --> O["한 번에 하나만 조절"]
```

```mermaid
flowchart LR
  A["요청에 temperature + top_p"] --> M{"Claude 4.0~4.6?"}
  M -->|"예"| E["400 오류"]
  M -->|"아니오"| X["모델별 규칙 확인"]
```

## 예시
```python
# 좋음: 하나만
client.messages.create(model=..., temperature=0.3, ...)

# 피함: 둘 다 (일부 Claude 모델에서 400)
client.messages.create(model=..., temperature=0.3, top_p=0.9, ...)
```
실제로 어떤 값이 허용되는지는 사용 모델의 문서를 확인한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [temperature](#llm-temperature) | 분포의 날카로움 조절 |
| top-p | 누적 확률 기준 후보 자르기 |
| top-k | 후보 개수 고정 |
| [빔 탐색](#beam-search-decoding) | 샘플링이 아닌 여러 후보 유지 탐색 |

## 더 읽을거리
- [How to generate text (Hugging Face)](https://huggingface.co/blog/how-to-generate) — 직접 읽음.
- [inspect_ai 이슈 #5714](https://github.com/UKGovernmentBEIS/inspect_ai/issues/5714) — 직접 읽음.
- [Claude API temperature·top_p 오류 검색 결과 모음](https://kunavo.com/guides/claude-api-temperature-top-p-both-specified) — 검색 요약만 확인, 공식 문서 아님.
