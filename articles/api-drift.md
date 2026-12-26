# 외부 API 변경(드리프트)

> 자동화가 의존하는 외부 서비스의 응답 형식·필드·동작이 어느 날 바뀌어서 멀쩡하던 자동화가 고장 나는 일. 자동화 유지 비용이 연 15~40%나 드는 대표 원인이다.

## 쉽게 말하면
택배 송장 양식이 어느 날 바뀌었는데 내 자동 분류기는 옛 양식만 읽을 줄 안다면 갑자기 분류가 엉망이 된다. 외부 서비스는 내가 통제할 수 없으므로 "언제든 바뀐다"는 전제로 설계하고 이상을 빨리 알아채야 한다.

## 자세히
(확인: Rioja "AI Agent ROI: Is an Automation Worth Building?"(직접 열람), Claude Platform "Model deprecations"(직접 열람), 2026-12.)
- **유지 비용의 원인(Rioja)**: 에이전트가 고장 나는 흔한 이유로 ① **상대 API의 응답 형식 변경** ② 모델 업데이트 뒤 프롬프트 오작동 ③ 테스트 세트에 없던 예외 ④ 의존 라이브러리 폐기를 든다. 변동성 높은 API나 프롬프트 튜닝이 잦은 워크플로는 유지 비용을 빌드의 **30~40%**로, 안정적이면 약 **20%**로 가정한다([지속 유지 비용](#ongoing-maintenance-budget)).
- **모델 API도 외부 API다**: Claude Platform은 모델을 수명주기로 관리하고 폐기 전 최소 60일 공지한다. 또 요청 파라미터가 폐기되기도 한다(`temperature`·`top_p`·`top_k`는 API 버전 `2026-10-21`에서 제거되어 400 오류). 모델·파라미터 변경은 [모델 업데이트 회귀](#model-update-regression)로 다룬다.
- **방어 설계(해석)**: ① 응답을 **스키마로 검증**(필드 누락·타입 변화를 즉시 오류로) ② 계약 테스트·합성 모니터(정기적으로 샘플 호출해 형식 확인) ③ 버전이 있는 API는 **버전 고정** ④ 실패 시 안전하게 멈추고 사람에게 알림(조용히 틀린 결과를 내지 않기) ⑤ 공급자의 변경 공지·변경 로그 구독 ⑥ 의존 수를 줄이고 어댑터 계층 뒤에 격리.
- **운영비와의 구분**: 로그를 보고 장애를 확인하는 시간은 운영비, 고치고 갱신하는 일은 유지 예산이다(Rioja).

## 그림으로 보기
```mermaid
flowchart LR
  A["외부 API 응답 형식 변경"] --> B["자동화가 필드를 못 찾음"]
  B --> C["오류 또는 조용한 오결과"]
  C --> D["유지 예산으로 수정"]
```
```mermaid
flowchart TD
  D["방어"] --> D1["스키마 검증"]
  D --> D2["계약 테스트·합성 모니터"]
  D --> D3["버전 고정"]
  D --> D4["실패 시 멈춤 + 알림"]
```

## 예시
환율 API가 `rate` 필드를 `data.rate`로 옮기면 자동 정산 스크립트가 `None`을 읽어 0원으로 계산할 수 있다. 응답 스키마 검증을 두면 첫 호출에서 오류를 내고 담당자에게 알림이 가 정산 사고를 막는다(일반적 사례).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 외부 API 드리프트 | 상대 서비스의 형식·동작 변경 |
| [데이터 드리프트](#data-drift) | 입력 데이터 분포의 변화 |
| [모델 업데이트 회귀](#model-update-regression) | 모델 교체로 결과가 달라짐 |
| [지속 유지 비용](#ongoing-maintenance-budget) | 이런 고장을 고치는 연간 예산 |

## 더 읽을거리
- [AI Agent ROI: Is an Automation Worth Building? (Rioja)](https://alejandrorioja.com/ai-agent-roi-how-i-decide-whether-automation-worth-building/) — 고장 원인과 유지 비율(직접 읽음, 개인 블로그).
- [Model deprecations (Claude Platform 문서)](https://platform.claude.com/docs/en/about-claude/model-deprecations) — 모델·파라미터 폐기(직접 읽음).
