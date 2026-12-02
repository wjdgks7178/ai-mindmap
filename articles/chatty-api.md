# 수다스러운 API

> 자원이 너무 잘게 나뉘어 있어서 클라이언트가 필요한 정보를 얻으려고 요청을 여러 번 보내야 하는 API 설계(chatty API). 요청마다 드는 고정 비용 때문에 전체가 느려진다.

## 쉽게 말하면
식당에서 물, 수저, 냅킨, 메뉴판을 각각 따로 불러야 가져다준다면 손님도 직원도 지친다. "기본 세팅 한 번"으로 한꺼번에 주는 편이 효율적이다. 다만 손님이 필요 없는 것까지 잔뜩 주는 것도 낭비다.

## 자세히
(Microsoft Azure Architecture Center의 "Chatty I/O antipattern"과 "Web API design best practices" 직접 확인 2026-12.)
- **정의(문서)**: 웹 API가 작은 자원을 아주 많이 노출하면 클라이언트가 필요한 데이터를 얻으려 여러 요청을 보내야 한다. 이런 API를 chatty 웹 API라 부르고 피하라고 한다. 모든 웹 요청은 서버에 부하를 주므로 요청이 많을수록 부하가 커진다.
- **원인 사례(Chatty I/O)**: ① 개별 레코드를 DB에 따로 읽고 쓰기, ORM이 자식 레코드를 하나씩 가져오는 **N+1 문제** ② 하나의 논리적 연산을 여러 HTTP 요청으로 구현(사용자의 사용자명·성별·생년월일을 각각 다른 GET으로 노출) ③ 파일에 조금씩 계속 읽고 쓰기. 문서는 네트워크 호출이 계산보다 본질적으로 느리고 요청마다 상당한 오버헤드가 있다고 설명한다.
- **해결(문서)**: 요청을 **더 크고 더 적은 단위**로 묶는다. DB는 여러 쿼리 대신 조인을 포함한 한 번의 쿼리로, API는 `users/1/username` 대신 `users/1` 하나로 사용자를 돌려준다. 파일 I/O는 메모리에 모아 한 번에 쓴다.
- **측정 사례(문서)**: 하위 범주의 제품과 가격 이력을 N+1로 가져오던 메서드가 한 번 호출에 SELECT 45개를 실행했다. 이를 한 번의 쿼리로 바꾸자 부하 1,000명에서 평균 요청 시간이 거의 1분에서 5~6초로 줄었고 처리량이 분당 410건에서 3,970건으로 늘었다(특정 샘플 앱의 부하 시험 결과이며 일반화하면 안 된다).
- **균형(문서의 Considerations)**: 요청 수를 줄이는 대신 응답이 커진다. 클라이언트가 자주 일부만 필요하다면 별도 호출이 나을 수 있다(Extraneous Fetching 안티패턴). 자주 쓰는 정보와 드물게 쓰는 정보를 나눠 앞의 것만 돌려주는 방법, 캐싱, 일괄(bounded batch) 연산도 거론된다. 필요한 것만 가져오라는 점도 같이 강조한다.
- **API 설계 가이드(문서)**: 자원 URI는 `collection/item/collection`보다 복잡하지 않게, 작은 자원을 과도하게 만들지 말고 관련 정보를 비정규화해 더 큰 자원으로 묶는 것을 고려하라고 한다. 단 대형 객체 조회는 지연과 대역폭 비용을 늘릴 수 있으니 균형을 맞춘다. DB 구조를 그대로 반영한 API는 공격 표면을 넓히고 정보 노출 위험이 있으니 중간 매핑 계층을 두라고도 한다.
- **감지법(문서)**: 지연이 높고 처리량이 낮고, 같은 서비스·파일·데이터 저장소에 작은 요청이 많이 나가는 모습. 운영 모니터링 → 부하 시험 → 요청별 텔레메트리 → 프로파일링 순으로 찾는다. 평균이 아니라 가장 느린 인스턴스의 추적을 본다.
- **AI 에이전트·LLM과 연결(이 지도의 해석)**: 도구(API)가 잘게 쪼개져 있으면 에이전트가 같은 정보를 얻으려 도구를 여러 번 호출해 토큰·지연이 늘어난다. 에이전트용 도구는 의도 단위로 묶어 설계한다(상세 이름은 [자원 이름 짓기](#rest-resource-naming)와 함께 고려).

## 그림으로 보기
```mermaid
sequenceDiagram
  participant C as 클라이언트
  participant S as 서버
  C->>S: GET users/1/username
  C->>S: GET users/1/gender
  C->>S: GET users/1/dateofbirth
  Note over C,S: 요청 3번, 왕복 3번
```
```mermaid
flowchart LR
  A["수다스러운: 요청 여러 번"] -->|"묶기"| B["덩어리: GET users/1 한 번"]
  B --> T["트레이드오프: 응답이 커짐"]
```

## 예시
주문 화면이 주문·고객·상품 3개 API를 각각 부르던 구조를 `GET /orders/42?include=customer,items`로 바꿔 요청 수를 줄였다. 모바일 화면에서 상품 이미지 원본까지 모두 내려오던 문제는 필요한 필드만 고르는 옵션으로 보완했다(가상 사례).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 수다스러운 API | 작은 요청이 너무 많음 |
| 덩어리(chunky) API | 한 요청에 관련 정보를 묶음 |
| 과도한 가져오기 | 필요 없는 데이터까지 가져옴(반대 방향) |
| [자원 이름 짓기](#rest-resource-naming) | 자원을 어떤 단위·이름으로 노출할지 |

## 더 읽을거리
- [Chatty I/O antipattern (Azure Architecture Center)](https://learn.microsoft.com/en-us/azure/architecture/antipatterns/chatty-io/) — 원인·해결·측정 사례(직접 확인).
- [Web API design best practices (Azure Architecture Center)](https://learn.microsoft.com/en-us/azure/architecture/best-practices/api-design) — 작은 자원 피하기 지침(해당 절 확인).
