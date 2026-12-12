# base_url 바꿔 끼우기

> 많은 로컬·타사 모델 서버가 OpenAI 형식의 API를 흉내 내므로, **클라이언트 코드는 그대로 두고 `base_url`(와 모델 이름)만 바꿔** 다른 서버로 보낼 수 있다. 로컬 모델 실험이나 공급자 교체에 편하지만, 모든 기능이 똑같이 되는 것은 아니다.

## 쉽게 말하면
전기 콘센트 모양이 같으면 어느 회사 가전이든 꽂을 수 있듯, 요청 모양이 같으면 서버만 갈아 끼울 수 있다. 다만 콘센트 모양이 같다고 전압·용량까지 같은 것은 아니다.

## 자세히
Ollama의 OpenAI 호환 문서(열어 확인):
- **설정**: 클라이언트의 base URL을 `http://localhost:11434/v1/`로 지정한다. **API 키는 클라이언트가 요구할 뿐 서버가 무시**하므로 `'ollama'` 같은 아무 값이나 넣는다.
- **지원되는 엔드포인트**: `/v1/chat/completions`(스트리밍, JSON 모드, `seed`, 비전은 base64 이미지만, 도구, 추론 제어), `/v1/completions`, `/v1/models`, `/v1/embeddings`(`dimensions` 지원), `/v1/responses`(상태 없는 방식만).
- **클라우드**: `https://ollama.com/v1`에 `OLLAMA_API_KEY`로 접근.
- **파이썬 예(개념)**:
```python
from openai import OpenAI
client = OpenAI(base_url="http://localhost:11434/v1/", api_key="ollama")
r = client.chat.completions.create(model="내가-받은-모델", messages=[{"role":"user","content":"안녕"}])
```
- **바꿀 때 점검(일반 지식)**: ① 모델 이름이 서버가 가진 이름과 같은가 ② 지원하지 않는 파라미터를 보내고 있지 않은가([부분 호환의 함정](#partial-compatibility)) ③ 컨텍스트 길이·도구 호출 품질이 모델마다 다르다 ④ 환경변수(`OPENAI_BASE_URL`)로 빼 두면 코드 수정 없이 전환 가능.
- 동일 API 형식이라도 **응답 품질·속도·가격**은 완전히 별개다.

## 그림으로 보기
```mermaid
flowchart LR
  C["내 코드 (OpenAI SDK)"] --> B{"base_url"}
  B -- "https://api.openai.com" --> O["OpenAI"]
  B -- "http://localhost:11434/v1" --> L["로컬 Ollama"]
  B -- "다른 호환 서버" --> X["타사"]
```
```mermaid
flowchart TD
  S["서버 교체"] --> S1["모델 이름 확인"]
  S --> S2["미지원 파라미터 제거"]
  S --> S3["컨텍스트·도구 품질 시험"]
```

## 예시
- 개발은 로컬 Ollama로 돈 안 들이고 하고, 배포 시 환경변수로 상용 API로 바꾼다.
- 개인정보가 있는 문서는 로컬 서버로 보내 외부 전송을 피하는 구성(보안 정책 확인 필요).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| base_url 교체 | 같은 형식의 다른 서버로 보냄 |
| [부분 호환](#partial-compatibility) | 형식은 같아도 빠진 기능이 있음 |
| [OpenAI 호환 API](#openai-compatible-api) | 상위 개념 |
| LiteLLM 같은 게이트웨이 | 여러 공급자를 하나의 형식으로 중계 |

## 더 읽을거리
- [Ollama — OpenAI compatibility](https://docs.ollama.com/api/openai-compatibility) — base URL, 지원·미지원 기능(열어 확인)
