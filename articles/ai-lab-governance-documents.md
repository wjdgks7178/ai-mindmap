# AI 연구소 거버넌스 문서

> 프런티어 AI 연구소가 스스로 정해 공개한 헌장·안전 정책 문서들. 위험 능력에 어떻게 대비하고 어떤 조건에서 개발·배포를 멈추겠다는지를 적는다.

## 쉽게 말하면
회사가 "우리는 이런 원칙으로 일하고, 이런 신호가 보이면 브레이크를 밟겠다"고 공개로 써 둔 사내 헌법입니다. 법이 강제하지 않는 영역을 자율 규칙으로 채우며, 외부가 이를 읽고 약속을 지키는지 감시할 수 있게 합니다.

## 자세히
| 문서 | 조직 | 핵심 |
|---|---|---|
| OpenAI Charter | OpenAI | 4원칙(광범위한 이익 공유·장기적 안전·기술적 리더십·협력적 자세), [중단하고 돕는 조항](#stop-and-assist-clause) |
| Responsible Scaling Policy | Anthropic(2023) | [ASL 단계](#asl-levels)별 조치, 미충족 시 학습 중단 |
| Frontier Safety Framework | Google DeepMind(2024-05-17) | 핵심 역량 수준(CCL), 조기 경고 평가, 4개 위험 영역 |
| Preparedness Framework | OpenAI(2025-04-15 개정) | 추적 카테고리, High/Critical, 안전자문그룹(SAG) |
- **공통 구조**: ① 위험한 능력 정의 ② 그 근처인지 주기적 평가 ③ 임계에 닿으면 보안·배포 조치 ④ 조치를 못 채우면 개발·배포 제한.
- **차이점**: OpenAI의 개정판은 다른 개발사가 비슷한 안전장치 없이 고위험 시스템을 내놓으면 요건을 조정할 수 있되, 환경 변화를 엄격히 확인·공개하고 안전 수준은 유지해야 한다고 명시(2025-04-15). 안전자문그룹이 권고하고 최종 결정은 경영진이 한다. Anthropic은 이사회 승인과 Long Term Benefit Trust 협의를 둡니다.
- **한계**: 자율 규범이라 법적 강제력이 없고, 평가와 판정을 회사가 직접 하며, 경쟁 압력에 따라 개정될 수 있다는 비판이 있다(일반 논의).
- **읽는 법**: 문서의 날짜·버전, 임계의 정의, 조치의 구속력, 외부 감사 여부를 확인.

## 그림으로 보기
```mermaid
flowchart LR
    D["위험 능력 정의"] --> E["주기적 평가"] --> T{"임계 근접?"}
    T -- "예" --> M["보안·배포 조치"] --> O{"조치 충족?"}
    O -- "아니오" --> H["개발·배포 제한"]
    T -- "아니오" --> C["계속"]
```

```mermaid
flowchart TD
    G["거버넌스 문서"] --> O["OpenAI Charter · Preparedness"]
    G --> A["Anthropic RSP"]
    G --> Go["Google DeepMind FSF"]
```

## 예시
- 기업 AI 거버넌스 교육에서 위 표를 비교 과제로 주고 "우리 회사 정책에 가져올 요소"를 고르게 한다.
- 새 모델 발표 때 시스템 카드·평가 보고서가 어떤 문서의 조건과 연결되는지 읽는 연습.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 연구소 거버넌스 문서 | 자율 공개 규범 |
| 법률(EU AI Act 등) | 외부 강제 규제 |
| 시스템 카드 | 개별 모델의 평가·위험 보고 |
| 윤리 원칙 선언 | 일반 가치 선언. 임계·조치 구조가 약함 |

## 더 읽을거리
- [OpenAI Charter](https://openai.com/charter/) · [Updating our Preparedness Framework](https://openai.com/index/updating-our-preparedness-framework/) — OpenAI 문서.
- [Anthropic's Responsible Scaling Policy](https://www.anthropic.com/news/anthropics-responsible-scaling-policy) — Anthropic RSP(2023).
- [Frontier Safety Framework (Google DeepMind)](https://deepmind.google/discover/blog/introducing-the-frontier-safety-framework/) — Google DeepMind.
