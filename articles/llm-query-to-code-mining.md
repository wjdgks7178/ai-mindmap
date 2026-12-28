# LLM 질의-코드 변환 마이닝

> 사람이 쓴 자연어 질의("우회전 차 앞으로 끼어드는 자전거")를 LLM이 실행 가능한 코드로 바꾸고, 그 코드를 주행 로그에서 돌려 해당 장면을 찾는 시나리오 마이닝 방식.

## 쉽게 말하면
도서관에서 "작년 여름에 새로 들어온 추리소설 중 300쪽 이하" 같은 부탁을 사서에게 하면 사서는 머릿속에서 검색 조건을 만든다. 이 방식은 LLM이 사서의 머릿속 조건을 **프로그램**으로 적어 서가 전체에 자동 실행하는 것이다. 프로그램이 틀리면 오류 메시지를 보여 주며 다시 쓰게 할 수 있다는 점이 강점이다.

## 자세히
(확인: RefAV arXiv:2505.20981 초록, Argoverse 2 챌린지 기술 보고서 arXiv:2506.11124 초록, AutoMine arXiv:2606.11874 초록을 직접 읽음. 챌린지 순위는 팀 주장)
- **기본 구조**: ① 도메인 원자 함수 API(움직임·관계·논리 조합, 예: `moving`, `near`, `scenario_and`)를 정의 → ② LLM이 질의와 API 설명으로 파이썬 코드 작성 → ③ 코드가 3D 추적 궤적을 걸러 지칭 대상을 반환. RefAV 논문 해설(2차 출처)에서 API를 주는 것이 블랙박스 LLM 대비 성능 향상의 핵심으로 보고됐다. → [RefAV](#refav-benchmark)
- **왜 코드인가**: LLM이 3D 궤적 전체를 직접 읽게 하면 느리고 부정확하다. 코드는 ① 결정적으로 실행되고 ② 수천 개 로그에 반복 적용되며 ③ 사람이 읽고 고칠 수 있다.
- **개선 기법(2025 챌린지 보고서, 2506.11124)**:
  - **반복 오류 수정**: 생성한 코드가 런타임 오류를 내면 오류 메시지를 LLM에 되먹여 재작성.
  - **공간 인식 프롬프트**: 다중 객체 공간 관계 함수를 LLM이 잘못 쓰던 문제를 프롬프트 설계로 보정.
  - 보고: Gemini 2.5 Pro로 공식 테스트셋 HOTA-Temporal 52.37, Qwen2.5-VL-7B·Gemini 2.5 Flash도 일관된 향상.
- **2026 챌린지(AutoMine, 2606.11874)**: 의미를 보존하는 프롬프트 증강(표현이 바뀌어도 같은 코드가 나오게), 궤적 함수 + VLM 기반 함수(지각 노이즈·열린 세계 시각 단서 보완), 실제 로그로 실행한 결과를 이용한 코드 개선. 저자 보고: HOTA-Temporal 36.38, Timestamp BA 77.21(트랙·지표 설정이 달라 2025 수치와 비교 불가).
- **한계**: 코드 생성 능력에 크게 의존하고, API에 없는 조건(날씨·조명)은 못 쓰며, 함수를 늘리면 확장이 어렵다(RefAV 논문 해설). LLM이 만든 코드가 의미상 틀려도 실행은 되므로 검증이 필요하다.

## 그림으로 보기
```mermaid
sequenceDiagram
  participant U as 사용자
  participant L as LLM
  participant R as 로그 실행기
  U->>L: 자연어 질의 + 원자 함수 API
  L->>R: 파이썬 코드
  R-->>L: 오류 또는 결과
  L->>R: 수정한 코드
  R-->>U: 해당 장면·대상 궤적
```
```mermaid
flowchart LR
  A["질의"] --> B["프롬프트 증강<br/>표현 흔들림 줄임"]
  B --> C["코드 생성"]
  C --> D["실행 피드백으로 개선"]
  D --> E["궤적 함수 + VLM 함수"]
  E --> F["결과 장면"]
```

## 예시
질의: "보행자가 횡단보도에서 정차한 차량 앞을 지나간다". LLM 출력(개념 코드): `peds = scenario_and(category('pedestrian'), on_crosswalk()); cars = scenario_and(category('car'), stationary()); return heading_toward(peds, cars)`. 오류가 나면 메시지를 붙여 한 번 더 요청한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 질의-코드 변환 | LLM이 코드 작성, 결정적 실행 |
| VLM 직접 판정 | 영상을 모델이 직접 보고 답함. RefAV에서 기성 VLM은 낮은 성능 |
| [행동 기반 마이닝](#behavior-triggered-mining) | 질의 없이 사건 신호로 찾음 |
| 텍스트-SQL | 같은 계열 발상. 도메인이 데이터베이스 |

## 더 읽을거리
- [Technical Report for Argoverse2 Scenario Mining Challenges on Iterative Error Correction and Spatially-Aware Prompting](https://arxiv.org/abs/2506.11124) — 오류 되먹임·프롬프트(초록 읽음).
- [AutoMine Solution for AV2 2026 Scenario Mining Challenge](https://arxiv.org/abs/2606.11874) — 프롬프트 증강·실행 피드백(초록 읽음).
- [RefAV (arXiv:2505.20981)](https://arxiv.org/abs/2505.20981) — 벤치마크 정의(초록 읽음).
