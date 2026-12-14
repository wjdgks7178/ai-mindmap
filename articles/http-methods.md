# HTTP 메서드(GET·POST…)

> 웹 요청이 서버에게 **무엇을 하고 싶은지** 알리는 동사. 읽기는 GET, 만들기·실행은 POST, 통째 교체는 PUT, 부분 수정은 PATCH, 삭제는 DELETE.

## 쉽게 말하면
식당 주문 방식과 같다. "메뉴 보여 주세요"(GET), "이걸 새로 주문할게요"(POST), "내 주문을 이걸로 전부 바꿔 주세요"(PUT), "여기서 양파만 빼 주세요"(PATCH), "주문 취소"(DELETE).

## 자세히
MDN 문서를 확인했다.
| 메서드 | 안전 | 멱등 | 용도 |
|---|---|---|---|
| GET | 예 | 예 | 데이터 조회. 요청 본문을 두지 않는 것이 원칙 |
| POST | 아니오 | 아니오 | 리소스 생성·작업 실행(폼 제출 등), 부수 효과 발생 |
| PUT | 아니오 | 예 | 대상 리소스를 요청 내용으로 **전부 교체** |
| PATCH | 아니오 | 아니오 | **부분 수정** |
| DELETE | 아니오 | 예 | 리소스 삭제 |
- **안전(safe)**: 서버 상태를 바꾸지 않아야 한다. 다섯 중 GET만 해당.
- **멱등(idempotent)**: 같은 요청을 여러 번 보내도 한 번 보낸 것과 효과가 같다. PUT·DELETE는 멱등, POST·PATCH는 아니다. 그래서 네트워크 오류 후 **재시도**할 때 POST는 중복 생성 위험이 있다.
- 캐시: POST·PATCH는 응답에 신선도 정보와 `Content-Location`이 있을 때만 캐시 가능.
- AI API는 대부분 `POST`로 호출한다(본문에 프롬프트를 담기 때문).

## 그림으로 보기
```mermaid
flowchart LR
  C["클라이언트"] -->|"GET /items"| S["서버: 조회"]
  C -->|"POST /items"| S2["서버: 생성"]
  C -->|"PUT /items/1"| S3["서버: 교체"]
  C -->|"DELETE /items/1"| S4["서버: 삭제"]
```
```mermaid
flowchart TD
  R["재시도해도 안전한가"] --> I{"멱등?"}
  I -->|"예: GET·PUT·DELETE"| Y["재시도 OK"]
  I -->|"아니오: POST·PATCH"| N["중복 방지 키 필요"]
```

## 예시
```bash
curl https://api.example.com/items          # GET
curl -X POST https://api.example.com/items -d '{"name":"a"}'  # POST
```
- AI 챗 API 호출은 POST. 같은 요청을 재시도하면 응답이 두 번 청구될 수 있으므로 타임아웃 처리에 주의한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| PUT | 전체 교체 |
| PATCH | 일부만 수정 |
| POST | 생성·실행, 멱등 아님 |
| [HTTP 기초](#http-basics) | 상위 노드 |

## 더 읽을거리
- [HTTP request methods (MDN)](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Methods) — 표와 정의.
