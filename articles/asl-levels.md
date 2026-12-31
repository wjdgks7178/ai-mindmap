# ASL 단계

> AI Safety Levels. Anthropic RSP에서 모델의 위험 능력에 따라 필요한 안전·보안 조치의 강도를 나눈 단계(ASL-1~).

## 쉽게 말하면
생물 실험실에 위험도별 보호 등급(BSL-1~4)이 있듯, AI 모델에도 위험 능력별 등급을 매겨 등급이 높을수록 더 엄격한 금고·점검·배포 규칙을 적용하는 체계입니다.

## 자세히
(Anthropic RSP 소개 페이지, 2023 기준)
- **ASL-1**: 의미 있는 치명적 위험이 없는 시스템. 예: 2018년 수준의 LLM, 체스 AI.
- **ASL-2**: 위험 능력의 초기 징후는 있으나 신뢰성이 낮거나 검색엔진 대비 새로운 정보가 없어 아직 유용하지 않은 시스템. 당시의 LLM(Claude 포함)이 해당. 조치는 백악관 자발적 약속과 상당 부분 겹칩니다.
- **ASL-3**: 검색엔진·교과서 같은 비AI 기준보다 치명적 오용 위험을 실질적으로 높이거나 저수준 자율 능력을 보이는 시스템. 요구: 매우 강화된 보안, 세계 최고 수준 레드팀의 적대적 테스트에서 의미 있는 치명적 오용 위험이 발견되면 **배포하지 않는다**는 약속.
- **ASL-4 이상**: 당시엔 미정의. 해석가능성으로 특정 치명적 행동이 일어날 가능성이 낮음을 입증하는 등 미해결 보증 방법이 필요할 수 있고, ASL-3에 도달하기 전에 ASL-4 조치를 작성하겠다고 약속.
- **비교**: Google DeepMind의 Frontier Safety Framework는 위험 영역 4개(자율성·생물보안·사이버보안·ML R&D)에서 **핵심 역량 수준(CCL)**을 정의하고 조기 경고 평가로 접근 여부를 점검하며, 완화는 모델 가중치 보안과 배포 완화로 나뉩니다. OpenAI Preparedness Framework(2025-04-15)는 추적 카테고리(생물·화학, 사이버, AI 자기 개선)와 **High/Critical** 능력 수준을 사용합니다.
- **주의**: 단계 정의와 현재 모델의 배치는 이후 개정되었을 수 있고 이번에 확인하지 못했다.

## 그림으로 보기
```mermaid
flowchart LR
    A1["ASL-1: 의미 있는 위험 없음"] --> A2["ASL-2: 초기 징후"] --> A3["ASL-3: 오용 위험 실질 증가"] --> A4["ASL-4+: 미정의"]
```

```mermaid
flowchart TD
    A3["ASL-3 요구"] --> S["강화된 보안"]
    A3 --> R["최고 수준 레드팀 테스트"]
    R --> D["치명적 위험 발견 시 배포 보류"]
```

## 예시
- 사내 AI 위험 분류표를 만들 때 "경미/중간/치명" 등급별로 필요한 승인·테스트 절차를 정하는 방식의 참고.
- 교육: 위험 등급이 올라갈수록 요구 조치가 커지는 "비례 규제" 개념 설명.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| ASL | Anthropic의 위험 수준 체계 |
| CCL (Google DeepMind) | 핵심 역량 수준, 위험 영역별 임계 |
| High/Critical (OpenAI) | 기존 피해 증폭 / 전례 없는 피해 경로 |
| [EU AI Act 위험 등급](#eu-ai-act) | 법적 용도별 위험 분류(능력 임계가 아님) |

## 더 읽을거리
- [Anthropic's Responsible Scaling Policy](https://www.anthropic.com/news/anthropics-responsible-scaling-policy) — ASL-1~4 설명.
- [Updating our Preparedness Framework (OpenAI, 2025-04-15)](https://openai.com/index/updating-our-preparedness-framework/) — High/Critical 수준.
