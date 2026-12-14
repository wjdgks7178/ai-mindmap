# 리처드슨 성숙도 모델

> 웹 API가 얼마나 REST답게 설계됐는지를 **Level 0~3 네 단계**로 설명하는 모델. 단일 엔드포인트에서 시작해 자원(URI), HTTP 동사, 하이퍼미디어 링크(HATEOAS) 순으로 발전한다. 평가 도구가 아니라 **학습 도구**다.

## 쉽게 말하면
병원 예약 시스템을 만든다고 하자. Level 0은 "전화번호 하나로 모든 업무를 접수", Level 1은 "의사별·시간대별로 접수 창구를 나눔", Level 2는 "창구마다 조회·예약·취소 같은 표준 행동 사용", Level 3은 "접수증에 '다음에 할 수 있는 일' 안내가 적힘"이다.

## 자세히
(Martin Fowler의 "Richardson Maturity Model" 글을 2026-12-14에 읽었다.)
- **Level 0 — POX의 늪(글)**: HTTP를 자체 원격 호출의 **터널**로만 쓴다. 의사 예약 예에서 빈 시간 조회든 예약이든 모두 `/appointmentService` 한 엔드포인트로 XML을 보낸다.
- **Level 1 — 자원(글)**: 의사와 시간대마다 **고유 URI**(`/doctors/mjones`, `/slots/1234`)가 생긴다. 예약은 특정 슬롯에 POST한다. 객체 지향의 객체 식별에 비유한다.
- **Level 2 — HTTP 동사(글)**: 빈 시간은 안전한 `GET`, 예약은 `POST`. 성공하면 `201 Created`와 `Location` 헤더, 충돌하면 `200`에 오류 본문이 아니라 **`409 Conflict`**. 글은 오류에 **2xx가 아닌 응답**을 쓰라고 강조한다.
- **Level 3 — 하이퍼미디어 컨트롤(HATEOAS, 글)**: 응답에 **다음에 할 수 있는 동작의 링크**가 들어 있다. 빈 슬롯마다 예약 URI 링크가 있고, 예약 응답에는 취소·검사 추가 링크가 있다. 서버가 URI를 바꿔도 링크를 따라가는 클라이언트는 깨지지 않는다.
- **Fowler의 맺음말(글)**: 이 모델은 REST의 정의가 아니다. Fielding은 Level 3이 REST의 **전제 조건**이라고 본다. 모델은 **학습 도구이지 평가 수단이 아니며**, 각 단계는 분할 정복(Level 1), 표준 동사(Level 2), 발견 가능성(Level 3)이라는 설계 기법에 대응한다. 글쓴이는 REST가 항상 옳은 통합 방식인지는 아직 확신하지 못하지만 대부분의 상황에서 권한다고 한다.
- **AI 에이전트 맥락(해석)**: 링크로 다음 행동이 드러나는 Level 3 API는 에이전트가 문서 없이도 가능한 행동을 발견하는 데 유리할 수 있다. 다만 실제 에이전트 도구 설계에서는 의도 단위 도구가 더 흔하다([에이전트 친화 링크](#agent-friendly-api-links)).

## 그림으로 보기
```mermaid
flowchart TD
  L0["Level 0<br/>단일 엔드포인트 (HTTP는 터널)"] --> L1["Level 1<br/>자원별 URI"]
  L1 --> L2["Level 2<br/>HTTP 동사·상태 코드"]
  L2 --> L3["Level 3<br/>하이퍼미디어 링크 (HATEOAS)"]
```
```mermaid
flowchart LR
  A["Level 1: 분할 정복"] --- B["Level 2: 표준 동사"] --- C["Level 3: 발견 가능성"]
```

## 예시
```http
POST /slots/1234  → 201 Created
Location: /appointments/5678
{"links":[{"rel":"cancel","uri":"/appointments/5678"},{"rel":"addTest","uri":"/appointments/5678/tests"}]}
```
- 교육 소재: 자신의 사내 API가 몇 단계인지 점검하되 점수를 매기기보다 **개선 방향**을 찾는 체크리스트로 사용.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| Level 2 | 자원+동사+상태 코드. 실무 대부분의 "REST API" |
| Level 3(HATEOAS) | 응답에 링크 포함. 도입 사례는 적음 |
| RPC 스타일 | 동작 이름을 엔드포인트에 두는 방식 |
| [HATEOAS 링크](#hateoas-links) | Level 3의 구체 기법 |

## 더 읽을거리
- [Richardson Maturity Model (Martin Fowler)](https://martinfowler.com/articles/richardsonMaturityModel.html) — 4단계와 예시(직접 읽음).
