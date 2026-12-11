# 영상 구간 지정

> 영상 구간 지정(video clipping)은 모델에 영상을 줄 때 **시작·끝 시각(`start_offset`, `end_offset`)을 지정해 필요한 구간만 처리**시키는 방법이다. 지정한 구간만 과금되므로 비용과 지연을 크게 줄인다.

## 쉽게 말하면
두 시간짜리 회의 녹화에서 "예산 이야기"만 궁금하면 그 20분만 가위로 잘라 맡기면 된다. 전체를 맡기면 시간도 돈도 더 든다. 구간 지정은 가위질을 API가 대신해 주는 기능이다.

## 자세히
(Google AI Studio "Video understanding" 문서 직접 읽음, 2026-12-11. 필드 이름은 이 문서 기준.)
- **필드**: `processing` 객체 안에 `"type": "static"`과 함께 `start_offset`, `end_offset`을 문자열로 넣는다. 형식은 **초 단위 숫자 뒤에 `s`**(예: `"1200s"`, `"10.5s"`).
- **규칙**
  - 구간 지정은 **정적(static) 모드에서만** 동작한다.
  - `end_offset`이 영상 길이를 넘으면 영상 끝으로 **보정**된다.
  - `start_offset`이 영상 길이를 넘으면 HTTP 400 `INVALID_ARGUMENT`.
  - **지정한 구간만** 과금된다.
- **코드 예**
  ```python
  video_part = {
      "type": "video",
      "uri": video_file.uri,
      "mime_type": video_file.mime_type,
      "processing": {"type": "static", "start_offset": "1200s", "end_offset": "1500s"},
  }
  ```
- **다른 옵션과 조합**: 같은 `processing`에 `fps`(기본 1, 0 초과 24 이하), `content_layers`(`frames`·`audio`·`transcript` 조합)를 함께 둘 수 있다. 예를 들어 구간 지정 + 낮은 fps로 비용을 이중으로 줄인다.
- **쓰는 순서(요령)**: ① `content_layers: ["transcript"]`로 전체를 값싸게 훑어 관심 구간의 시각을 찾고 ② 그 구간만 프레임·오디오로 자세히 본다. 두 번 호출하는 대신 장편은 [에이전틱 처리](#agentic-video-understanding)가 이 탐색을 자동으로 한다.
- **한계**: 구간 경계에서 앞뒤 문맥이 잘린다. 질문이 구간 밖 설명에 의존하면 답이 틀릴 수 있어 앞뒤로 여유(예: 10~30초)를 둔다(일반 요령).

## 그림으로 보기
```mermaid
flowchart LR
  V["전체 영상 2시간"] --> C["start 1200s<br/>end 1500s"]
  C --> S["5분 구간만 처리"]
  S --> M["모델"]
  M --> O["답변"]
```
```mermaid
flowchart TD
  A["transcript만 요청<br/>저비용 탐색"] --> B["관련 구간 시각 파악"]
  B --> C2["그 구간만 clipping + 프레임"]
  C2 --> D["자세한 분석"]
```

## 예시
- 강의 영상 80분 중 질의응답 15분만 요약: `start_offset="3900s"`, `end_offset="4800s"`.
- 제품 시연 영상에서 특정 기능 장면만 프레임 분석해 UI 문서 작성.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 구간 지정 | 시간 범위를 잘라 과금·처리 |
| fps 조절 | 같은 구간에서 프레임 밀도를 조절 |
| [에이전틱 영상 이해](#agentic-video-understanding) | 모델이 스스로 구간을 탐색 |
| [영상 토큰 비용](#video-token-cost) | 구간 지정으로 줄어드는 비용 계산 |

## 더 읽을거리
- [Gemini API: Video understanding](https://aistudio.google.com/docs/video-understanding) — 클리핑 규칙·코드, 직접 읽음.
