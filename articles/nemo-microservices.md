# NeMo 마이크로서비스

> **NVIDIA NeMo 마이크로서비스**는 데이터 플라이휠을 구성하는 부품들(합성 데이터 생성, 미세조정, 평가, 가드레일, 추론 등)을 **독립된 서비스**로 제공하던 NVIDIA의 도구 모음이다. 다만 **보관(archived)되었고 2026-10-01 종료(sunset) 예정으로 안내**된 문서가 있어 현재 상태 확인이 필요하다.

## 쉽게 말하면
공장 라인의 각 공정(원료 손질, 조리, 품질검사, 안전검사)을 **따로 떼어 주문·교체할 수 있는 모듈**로 만든 것과 같다. 필요한 공정만 골라 연결해 학습·개선 루프를 돌린다.

## 자세히
(NVIDIA Data Flywheel 용어집, NeMo Microservices 보관 문서 확인. **보관 문서 기준이며 현재 제품 구성은 다를 수 있음**)
- **상태(중요)**: 확인한 문서는 **보관되어 더 이상 유지되지 않으며**, NeMo Microservices가 **2026년 10월 1일에 종료(sunset)될 예정**이고 새 개발은 **NeMo Platform**으로 옮겨 갔다고 안내한다. 오늘(2026-12-15) 기준으로는 이미 그 날짜가 지났으므로 **새로 시작한다면 NeMo Platform 문서를 확인**해야 한다(이 글은 해당 문서를 열지 않음).
- **마이크로서비스와 역할**(보관 문서)
  - **Data Designer**: 합성 데이터 생성.
  - **Customizer**: LoRA·SFT·DPO·임베딩 모델 미세조정.
  - **Evaluator**: 지표·벤치마크·LLM-as-a-judge로 품질 측정.
  - **Safe Synthesizer**: 개인정보 대체·프라이버시 통제가 있는 합성 데이터.
  - **Auditor**: AI 시스템의 보안 취약점 스캔.
  - **Guardrails**: 실시간으로 유해 콘텐츠·공격 차단.
  - **Inference**: 통합 게이트웨이로 모델 서빙.
  - **Studio UI**, 플랫폼 서비스(RBAC, OpenTelemetry, Milvus 연동).
- **플라이휠과의 연결**(NVIDIA 용어집): Curator(데이터셋 구성), Customizer(미세조정), Evaluator(벤치마크·합성 데이터·RAG 점검), Guardrails(안전)가 루프의 단계에 대응.
- **배포**: 로컬은 Docker 빠른 시작(Python 3.11+, Docker 28.3.0+, NGC CLI, build.nvidia.com 토큰). 운영은 **Kubernetes + Helm**. 접근에는 NVIDIA 조기 접근 조직에 묶인 NGC API 키가 필요했다.
- **일반 사용자에게**: 이런 서비스는 대기업·전용 GPU 환경 중심이다. 개인·소규모 팀은 개념(플라이휠 단계)을 이해하고 공개 도구로 같은 흐름을 구현하는 것이 현실적이다.

## 그림으로 보기
```mermaid
flowchart LR
  D["Data Designer / Curator: 데이터"] --> C["Customizer: 미세조정"]
  C --> E["Evaluator: 평가"]
  E --> G["Guardrails: 안전"]
  G --> I["Inference: 서빙"]
  I --> L["운영 로그·피드백"]
  L --> D
```
```mermaid
flowchart TD
  S["NeMo Microservices (보관)"] -->|"2026-10-01 종료 안내"| P["NeMo Platform으로 개발 이동"]
```

## 예시
- 교육용 설명: "플라이휠의 각 단계에 어떤 모듈이 대응하는가"를 표로 그려 개념을 가르친다.
- 실습이 필요하면 공개 도구(예: 오픈소스 평가·미세조정 라이브러리)로 같은 단계를 직접 구성한다. 구체 도구는 별도 확인.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| NeMo Microservices | 서비스 모듈 모음(보관·종료 안내) |
| NeMo Platform | 새 개발이 옮겨 간 후속(이 글에서 미확인) |
| NeMo 프레임워크 | 모델 학습용 라이브러리(별개 제품군, 일반 지식) |
| [데이터 플라이휠](#data-flywheel) | 이 도구들이 구현하려는 루프 |

## 더 읽을거리
- [Data Flywheel (NVIDIA Glossary)](https://www.nvidia.com/en-us/glossary/data-flywheel/) — 단계와 NeMo 마이크로서비스 대응.
- [NeMo Microservices docs (archived)](https://archive.docs.nvidia.com/nemo/microservices/latest/index.html) — 서비스 목록과 종료 안내.
