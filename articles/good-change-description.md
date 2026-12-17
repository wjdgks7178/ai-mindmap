# 좋은 변경 설명 (커밋·PR 설명)

> 변경 설명은 **"무엇을 바꿨나"와 "왜 바꿨나"를 남기는 영구 기록**이다. 첫 줄은 명령형 한 문장으로 짧고 구체적으로, 본문에는 문제·선택 이유·한계·배경을 적는다. AI 에이전트가 쓴 PR일수록 사람이 맥락을 되찾을 수 있게 이 틀을 지킨다.

## 쉽게 말하면
창고 상자에 붙이는 라벨이다. "물건"이라고만 적으면 열어 봐야 알지만, "겨울 이불 2벌, 습기 제거제 포함"이라고 적으면 열지 않고도 안다. 1년 뒤의 나와 동료가 읽을 라벨이다.

## 자세히
(Google Engineering Practices *Writing good CL descriptions*, 직접 읽음)
- **첫 줄(요약)**: 짧고 초점이 맞고 **무엇을 하는지 구체적**이어야 한다. 버전 이력에서 단독으로 읽혀야 한다. **완결된 명령형 문장**으로 쓴다 — "Delete the FizzBuzz RPC"처럼(“Deleting…”이 아니라). 뒤에 **빈 줄**.
- **본문(무엇과 왜)**: 해결하려는 문제, **이 접근이 최선인 이유**, 접근의 **단점**, 배경(버그 번호·벤치마크 결과·설계 문서 링크). **링크만 믿지 말고** 접근 불가에 대비해 문맥을 본문에 적는다. 작은 변경도 맥락이 필요하다.
- **태그**: 선택. 짧은 태그는 첫 줄에 가능하지만 길거나 많으면 요약을 가린다. 본문에 둘 수도 있다.
- **나쁜 예**: "Fix bug", "Fix build", "Add patch", "Phase 1" — 무엇이 왜 바뀌었는지 없다.
- **좋은 예의 유형**: 기능 변경(첫 줄 + 문제·해결 근거·구현), 리팩터링(큰 목표로 향하는 과정과 알려진 한계), 작은 변경(행동 + 이유 + 리뷰어가 필요한 맥락).
- **도구가 생성한 설명도 동일 기준**: 짧은 독립 첫 줄 + 정보 있는 본문.
- **갱신**: 리뷰 중 변경이 달라지니 병합 직전에 설명이 **현재 변경과 맞는지** 확인한다.
- AI 활용 팁(해석): 에이전트에게 "첫 줄은 명령형 50자 내외, 본문에 문제·선택 이유·한계·테스트 방법을 쓰라"고 지시하고, PR 템플릿에 같은 칸을 둔다.

## 그림으로 보기
```mermaid
flowchart TD
    T["첫 줄: 명령형 한 문장"] --> B1["빈 줄"] --> B2["본문: 문제"] --> B3["왜 이 접근인가"] --> B4["한계·단점"] --> B5["배경: 버그·벤치마크·문서"]
```
```mermaid
flowchart LR
    X["Fix bug"] -->|"고치기"| Y["Prevent null user in session refresh"]
```

## 예시
```text
Reject empty cart at checkout

Checkout crashed with a 500 when the cart had no items because
the total was computed from an empty list. Validate the cart first
and return 400 with a clear message.

Limitation: guests with expired carts still see the generic error.
Tested: unit test for empty cart, manual run of /checkout.
```

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 커밋 메시지 | 변경 한 단위의 기록 |
| PR 설명 | 여러 커밋을 묶는 리뷰용 설명. 같은 원칙 적용 |
| [PR(풀 리퀘스트)](#pull-request) | 변경 크기 관리. 설명은 그 의미 전달 |
| 코드 주석 | 코드의 현재 의미. 설명은 변경의 이유 |

## 더 읽을거리
- [Writing good CL descriptions (Google eng-practices)](https://google.github.io/eng-practices/review/developer/cl-descriptions.html) — 첫 줄·본문·예시(직접 읽음).
- [Small CLs (Google eng-practices)](https://google.github.io/eng-practices/review/developer/small-cls.html) — 작은 변경 기준(직접 읽음).
