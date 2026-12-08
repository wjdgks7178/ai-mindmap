# 반추상화 원칙

> 프레임워크가 이미 주는 기능을 **불필요하게 한 겹 더 감싸지 않고 직접 쓰자**는 원칙. 감싸는 층이 늘수록 코드를 이해하고 AI가 고치기 어려워지기 때문이다. Spec Kit 헌법의 제8조다.

## 쉽게 말하면
수도꼭지를 틀 때마다 "수도 요청 대행 서비스"를 거치게 만들면 고장 났을 때 어느 층이 문제인지 찾기 어렵다. 필요하지 않다면 수도꼭지를 직접 쓰는 편이 낫다.

## 자세히
(GitHub Spec Kit `spec-driven.md` 기준)
- **8.1 프레임워크 신뢰(Framework Trust)**: "Use framework features directly rather than wrapping them" — 프레임워크 기능을 감싸지 말고 직접 사용하라.
- **8.2 단일 모델 표현(Single Model Representation)**: 문서에는 조항 본문이 없고 게이트 질문("Single model representation?")으로만 나온다. 같은 개념을 여러 표현(DTO·도메인 모델·DB 모델)으로 중복 정의하지 않는 쪽의 의미로 읽힌다(해석, 원문 미확인).
- **게이트 체크리스트(원문)**: Anti-Abstraction Gate(제8조) — "Using framework directly?", "Single model representation?". 구현 전에 계획이 이 질문을 통과하는지 확인한다. 같은 문서의 Simplicity Gate는 "≤3개 프로젝트인가?", "미래 대비(future-proofing) 없음?", Integration-First Gate는 "계약 정의됐나?", "계약 테스트 작성됐나?"다.
- **왜 필요한가(해석)**: AI는 "나중에 DB를 바꿀 수 있게", "나중에 다른 서비스로 교체할 수 있게" 같은 *미래 대비 추상화*를 습관적으로 넣는 경향이 있다. 쓰지 않을 가능성이 있는 층은 읽을 코드와 버그 후보만 늘린다. 이 경향은 경험적 관찰이며 이 글에서 출처로 확인하지 않았다.
- **같은 맥락의 자동화 원칙**: Anthropic도 프레임워크가 프롬프트·응답을 가려 디버깅을 어렵게 하니 API로 시작하고 내부를 이해하라고 권한다([프레임워크 추상화의 위험](#framework-abstraction-risk)).
- **한계**: 추상화가 항상 나쁜 것은 아니다. 교체 가능성이 *실제로* 요구되거나 같은 코드가 3곳 이상에서 반복되면 정당하다. 원칙은 "근거 없는 추상화"를 막는다.
- 관련 조항은 [라이브러리 우선](#library-first)과 [계약 테스트](#contract-tests).

## 그림으로 보기
```mermaid
flowchart LR
    A["앱"] --> W1["래퍼 1"] --> W2["래퍼 2"] --> F["프레임워크"]
```

```mermaid
flowchart LR
    B["앱"] --> F2["프레임워크 직접 사용"]
```

## 예시
```python
# 근거 없는 래퍼
class DB:
    def get(self, id): return orm.session.get(User, id)
# 직접 사용
user = session.get(User, id)
```
- 교육 포인트: "AI에게 '미래에 바꿀 수 있게 추상화하지 마, 지금 필요한 것만'이라고 명시하라"는 프롬프트 습관.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 반추상화 | 근거 없는 래핑 금지 |
| 좋은 추상화 | 반복·교체 필요가 실제로 있을 때 |
| YAGNI(일반 원칙) | 필요하기 전엔 만들지 않기(같은 방향) |
| 라이브러리 우선 | 모듈 경계 설정(추상화와 별개) |

## 더 읽을거리
- [GitHub Spec Kit: spec-driven.md](https://github.com/github/spec-kit/blob/main/spec-driven.md) — 제8조와 Phase -1 게이트 원문.
- [Anthropic: Building effective agents](https://www.anthropic.com/engineering/building-effective-agents) — 프레임워크 추상화와 디버깅의 어려움.
