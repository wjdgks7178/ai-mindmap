# N+1 문제

> 목록 하나를 가져오는 쿼리 **1번** 뒤, 각 항목의 연관 데이터를 가져오느라 항목 수 **N번**의 쿼리를 더 날리는 성능 문제. 항목이 100개면 쿼리가 101번이 된다. AI가 만든 코드에서 특히 자주 보인다.

## 쉽게 말하면
도서관에서 책 100권 목록을 받은 뒤, **책마다 저자 정보를 알아보려고 사서에게 100번 따로 물어보는** 것이다. 처음부터 "책 목록과 저자 정보를 같이 주세요"라고 한 번만 물으면 된다.

## 자세히
(Django 공식 문서 `select_related`·`prefetch_related`를 2026-12-14에 읽었다. 다른 프레임워크도 같은 원리다.)
- **발생(Django 문서)**: 반복문 안에서 외래 키나 다대다 관계에 접근하면 객체마다 **추가 쿼리가 한 번씩** 발생한다(N+1 문제). 문서의 예: 피자 목록을 가져오는 쿼리 1번 + 피자마다 토핑을 조회하는 쿼리 N번.
- **해법 1: `select_related`(문서)**: 외래 키·일대일 관계를 **SQL JOIN으로 한 쿼리**에 가져온다. 문서는 이를 "더 복잡한 단일 쿼리로 성능을 높이는 도구"라고 한다.
  ```python
  e = Entry.objects.select_related("blog").get(id=5)  # 1 쿼리
  b = e.blog                                          # DB 접근 없음
  ```
  `select_related("author__hometown")`처럼 관계를 이어서도 쓸 수 있다.
- **해법 2: `prefetch_related`(문서)**: 관계마다 **별도 쿼리 1번**을 날리고 파이썬에서 합친다. `select_related`는 단일 값 관계에 한정되고, `prefetch_related`는 **다대다·다대일·GenericRelation**도 다룬다. 피자 예에서 `Pizza.objects.prefetch_related("toppings")`는 총 **2 쿼리**(피자 1 + 토핑 전체 1).
- **함께 쓰기(문서)**: `Restaurant.objects.select_related("best_pizza").prefetch_related("best_pizza__toppings")`는 2 쿼리다.
- **진단(제안)**: 쿼리 로그나 ORM의 쿼리 카운터로 **한 화면에서 쿼리 수가 목록 크기에 비례해 늘면** 의심한다. 테스트에서 쿼리 수 상한을 단언하면 재발을 막는다.
- **AI 코드 점검(제안)**: AI가 만든 API에서 직렬화 함수가 반복문 안에서 관련 객체를 접근하는지 본다. "쿼리 수를 줄여 줘, select_related/prefetch_related 적용" 같은 지시도 효과적이다.
- **주의**: JOIN이 항상 낫지는 않다. 다대다를 JOIN하면 행이 폭증할 수 있어 `prefetch_related`가 낫다(문서의 표).

## 그림으로 보기
```mermaid
flowchart TD
  A["목록 쿼리 1번"] --> B["항목 1의 관련 데이터 쿼리"]
  A --> C["항목 2의 관련 데이터 쿼리"]
  A --> D["… 항목 N"]
  B --> T["총 1+N 쿼리"]
  C --> T
  D --> T
```
```mermaid
flowchart LR
  P["N+1: 101 쿼리"] --> S["select_related: 1 쿼리 (JOIN)"]
  P --> F["prefetch_related: 2 쿼리"]
```

## 예시
```python
# 나쁜 예: 글 100개 → 쿼리 101번
for post in Post.objects.all():
    print(post.author.name)

# 개선: 1번
for post in Post.objects.select_related("author"):
    print(post.author.name)
```
- 교육 소재: 심부름 100번 vs 한 번에 묶어 부탁하기. 왕복 횟수가 성능을 좌우한다는 감각.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| N+1 | 반복 안의 개별 쿼리로 총 1+N번 |
| `select_related` | JOIN으로 한 쿼리에 |
| `prefetch_related` | 관계별로 쿼리 1번씩 + 메모리에서 결합 |
| [chatty API](#chatty-api) | 네트워크에서 같은 패턴이 나타나는 경우 |

## 더 읽을거리
- [QuerySet API reference (Django)](https://docs.djangoproject.com/en/5.1/ref/models/querysets/#select-related) — select_related·prefetch_related(직접 읽음).
