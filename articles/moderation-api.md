# Moderation API

> OpenAI가 제공하는 **무료 콘텐츠 분류 API**. 텍스트·이미지가 해로울 가능성이 있는지 `flagged` 여부와 13개 범주별 점수(0~1)로 알려 준다. 모델은 `omni-moderation-latest`다.

## 쉽게 말하면
식당 입구에서 "위험한 물건을 가졌는지"를 확인하는 간이 검색기다. 빠르고 비용이 들지 않아 모든 손님에게 한 번씩 돌려 볼 수 있다. 다만 최종 판단과 조치는 가게(서비스)가 정한다.

## 자세히
(OpenAI 개발자 문서의 "Moderation" 가이드를 직접 읽었다. 모델 이름·범주는 갱신될 수 있다.)
- **비용과 모델(문서)**: 무료. `omni-moderation-latest`가 텍스트와 이미지를 받고 오디오는 분류하지 않는다. 이미지 파일은 최대 20MB.
- **응답(문서)**: `flagged`(잠재적 유해 여부 불리언), `categories`(범주별 true/false), `category_scores`(범주별 0~1 신뢰도), `category_applied_input_types`(점수가 텍스트·이미지 중 무엇에 적용됐는지). 모델이 업데이트되므로 점수로 만든 자체 기준은 **재보정이 필요할 수 있다.**
- **13개 범주(문서)**: harassment, harassment/threatening, hate, hate/threatening, illicit, illicit/violent, self-harm, self-harm/intent, self-harm/instructions, sexual, sexual/minors, violence, violence/graphic.
- **입력 유형(문서)**: 텍스트 전용 범주(harassment, hate, illicit 계열, sexual/minors)와 텍스트·이미지 범주(self-harm 계열, sexual, violence 계열)가 있다. 이미지만 넣으면 텍스트 전용 범주는 0점이다.
- **다중 입력**: `text` 객체와 `image_url` 객체 배열을 보낸다. 알려진 CSAM은 이 모델에 보내지 말라고 안내하며 승인 기관은 별도 분류기를 쓴다.
- **인라인 사용(문서)**: Responses API에 `moderation` 객체를 넣으면 생성 요청에서 입력과 출력의 검열 결과도 받을 수 있다(CSAM 모델 제외).
- **활용 방식(해석)**: 입력과 출력 양쪽에 걸어 점수 임계값으로 차단·경고·사람 검토를 나눈다. 임계값은 서비스 위험도에 맞춰 정하고 오탐 점검 절차를 둔다([이의 신청과 오탐 점검](#abuse-appeal-process)).

## 그림으로 보기
```mermaid
flowchart LR
  I["사용자 입력(텍스트·이미지)"] --> M["Moderation API"]
  M --> S["flagged·category_scores"]
  S --> D{"임계값"}
  D -- 낮음 --> OK["처리"]
  D -- 높음 --> B["차단·경고·사람 검토"]
```
```mermaid
flowchart TD
  U["사용자"] --> IN["입력 검열"]
  IN --> LLM["모델 호출"]
  LLM --> OUT["출력 검열"]
  OUT --> R["응답 전달"]
```

## 예시
```python
result = client.moderations.create(
    model="omni-moderation-latest",
    input=[{"type": "text", "text": "Text to classify"}],
)
print(result.results[0].flagged, result.results[0].category_scores)
```
- 어린이 교육용 챗봇은 `violence`, `self-harm` 점수가 낮은 임계값에서도 사람 검토로 보내도록 설정한다.
- 교육 활용: 같은 문장을 넣어 보고 점수·범주를 읽어 보며 "점수는 정책이 아니라 신호"임을 토론.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| Moderation API | 콘텐츠 위험 분류 점수 제공 |
| 시스템 프롬프트 제한 | 모델의 응답 범위를 지시로 제한 |
| [safety_identifier](#safety-identifier) | 위반자 추적용 사용자 ID |
| 사람 검토(HITL) | 점수로 못 가른 경우 최종 판단 |

## 더 읽을거리
- [OpenAI — Moderation](https://developers.openai.com/api/docs/guides/moderation) — 모델, 범주, 응답, 예제(직접 읽음).
- [OpenAI — Safety best practices](https://developers.openai.com/api/docs/guides/safety-best-practices) — 사용 권고(직접 읽음).
