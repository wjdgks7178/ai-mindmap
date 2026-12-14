# 제작 책임

> AI 유창성(AI Fluency) 프레임워크 4D 중 **Diligence(성실·책임)** 의 하위 역량. **어떤 AI 시스템을 쓰고 어떻게 상호작용할지 신중하게 선택**하는 책임이다.

## 쉽게 말하면
요리사가 재료와 조리 도구를 고르듯, AI도 "이 일에 이 도구가 맞는가, 어떤 정보를 넣어도 되는가"를 먼저 따지는 태도다. 쓰기 전에 책임이 시작된다.

## 자세히
Anthropic AI Fluency 용어 치트시트를 확인했다. 프레임워크는 Rick Dakan과 Joseph Feller가 개발했고 Anthropic 코스 자료에 쓰인다(CC BY-NC-SA 4.0).
- **4D**: Delegation(무엇을 AI에 맡길지) · Description(AI와 효과적으로 소통) · Discernment(출력·과정·행동을 비판적으로 평가) · **Diligence**(AI를 책임 있고 윤리적으로 사용).
- **Diligence의 정의**: AI 시스템과 상호작용에 대한 신중한 선택, **투명성 유지**, AI 활용 작업에 대한 **책임 수용**을 포함한다. 세 하위 역량이 있다.
- **제작 책임(Creation Diligence)**: **어떤 AI 시스템을 쓰고 어떻게 상호작용할지에 대해 신중한 것**.
- 실무 체크(제안): ① 업무 데이터의 민감도에 맞는 도구인가(사내 승인 도구인가) ② 입력해도 되는 정보 범위 ③ 도구의 한계(플랫폼 인식, Delegation의 하위 역량) ④ 라이선스·이용 약관 ⑤ 데이터 보관·학습 사용 설정.
- 다음 단계: 만든 뒤의 [투명성 책임](#transparency-diligence), 내보내기 전의 [배포 책임](#deployment-diligence).

## 그림으로 보기
```mermaid
flowchart LR
  T["업무 과제"] --> S["어떤 AI·어떤 방식?"]
  S --> C["제작 책임: 신중한 선택"]
  C --> W["작업"]
```
```mermaid
flowchart TD
  D["Diligence"] --> D1["제작 책임"]
  D --> D2["투명성 책임"]
  D --> D3["배포 책임"]
```

## 예시
- 고객 개인정보가 담긴 문서를 요약하려는 직원이 승인된 사내 AI만 쓰고, 개인정보는 마스킹한 뒤 입력.
- 교육 활동: 같은 과제에 쓸 수 있는 AI 도구 3개를 비교해 이유와 함께 고르게 한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 제작 책임 | 쓰기 전·중의 신중한 선택 |
| [투명성 책임](#transparency-diligence) | AI 사용을 알리는 정직 |
| [배포 책임](#deployment-diligence) | 결과를 검증하고 보증 |
| [Diligence 스킬](#diligence-skill) | 상위 노드 |

## 더 읽을거리
- [AI Fluency: Key Terminology Cheat Sheet (Anthropic)](https://assets.claude.com/4396730ed190e691a3712cf2fd6bfe35509deca2.pdf) — 용어 정의.
- [AI Fluency 코스](https://academy.claude.com/courses/ai-fluency-framework-foundations) — 프레임워크 코스.
