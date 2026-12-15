# 안전 프레임워크 위험 등급

> 안전 프레임워크 위험 등급은 AI 개발사가 **모델의 위험 능력이 어느 단계에 이르렀는지에 따라 요구되는 안전 조치를 달리 정하는 체계**다. Anthropic의 ASL, OpenAI의 High/Critical, Google DeepMind의 CCL이 대표적이다.

## 쉽게 말하면
생물 실험실에는 다루는 병원체가 위험할수록 더 엄격한 격리 시설(BSL 1~4)을 요구한다. 최첨단 AI 개발사도 "모델이 위험한 능력의 문턱을 넘으면 더 강한 안전장치 없이는 내놓지 않겠다"는 단계별 약속을 문서로 공개한다.

## 자세히
세 개발사 공식 문서를 열어 확인했다(2026-12-15 기준 요약, 개정이 잦다).
- **Anthropic RSP(Responsible Scaling Policy)**: ASL(AI Safety Level)은 미국 정부의 생물안전 등급(BSL)을 본뜬 것이다. 버전 1.0(2023-09-19)은 ASL-2·ASL-3를 정의했고 ASL-4를 미리 정하겠다고 약속했다. 버전 2.2(2025-05-14)에서는 ASL이 더 강한 안전·보안 조치 묶음을 뜻하게 되었고 ASL-2가 기준선이다. 모델 능력이 **능력 임계(Capability Threshold)**에 충분히 못 미치거나, 해당 ASL의 필수 안전장치를 갖추고 평가를 마쳐야 배포·보관할 수 있다. 버전 3.0(2026-02-24 발효)은 ASL 정의와 ASL-3 보안·배포 요건을 바꿨고, ASL-3 보안 표준에서 정교한 내부자와 국가에 포섭된 내부자를 제외한다고 한다(검색 요약; 본문은 직접 읽지 않음).
- **OpenAI Preparedness Framework**(2025-04-15 개정): 추적 범주는 생물·화학, 사이버보안, AI 자기 개선. 임계는 **High**(기존 해악 경로를 증폭)와 **Critical**(전례 없는 새 해악 경로). High는 배포 전에 위험을 충분히 줄이는 안전장치가 필요하고, Critical은 개발 중에도 필요하다. 안전자문그룹(SAG)이 검토해 경영진에 조언하고 최종 결정은 경영진이 한다.
- **Google DeepMind Frontier Safety Framework**: v3가 2025-09-22, 3.1이 2026-04-17. **Critical Capability Level(CCL)**은 완화 조치가 없다면 심각한 해악 위험이 커질 수 있는 능력 문턱. 유해한 조작, 오정렬(도구적 추론, ML R&D 가속, 지시·수정·종료 방해) 영역을 다룬다. 외부 출시 전 CCL에 도달하면 안전 사례 검토가 필요하고, ML R&D CCL은 대규모 내부 배포로 확대됐다. 3.1에서 덜 극단적 위험을 일찍 보는 Tracked Capability Level이 추가됐다.
- **공통점**: ① 능력 평가로 문턱 판단 ② 문턱 전에 조기 경보 평가 ③ 문턱을 넘으면 더 강한 완화 요구. **차이**: 용어·영역·의사결정 주체.
- 한계: 모두 자발적 약속이며 법적 구속은 별도다. 수치로 객관 비교하기 어렵고 정의가 개정되면 기준이 달라진다.

## 그림으로 보기
```mermaid
flowchart LR
  E["능력 평가·조기 경보"] --> T{"문턱 도달?"}
  T -->|"아니오"| B["기본 안전 조치"]
  T -->|"예"| S["강화된 안전·보안 조치"]
  S --> R["검토·승인 후 배포"]
```
```mermaid
flowchart TD
  F["개발사 체계"] --> A["Anthropic: ASL + 능력 임계"]
  F --> O["OpenAI: High / Critical"]
  F --> G["Google DeepMind: CCL + Tracked 레벨"]
```

## 예시
- 시스템 카드에서 "이 모델은 ASL-3 안전장치를 적용해 배포"라는 문구를 보면 해당 개발사의 정책 문서(RSP 버전)에서 그 단계의 요구사항을 찾아 대조한다.
- 도입 검토 시 개발사 프레임워크의 최신 개정일과 모델이 평가된 영역(생물·사이버·자기 개선 등)을 조달 체크리스트에 기록한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 위험 등급 | 능력 문턱에 따른 안전 요구 단계 |
| [시스템 카드](#system-card) | 개별 모델의 평가 결과 문서 |
| [AUP](#acceptable-use-policy) | 사용자가 하면 안 되는 용도 정책 |
| ISO·EU AI Act 등급 | 법·표준 기반의 위험 분류(별개 체계) |

## 더 읽을거리
- [Anthropic Responsible Scaling Policy v3.0](https://www-cdn.anthropic.com/e670587677525f28df69b59e5fb4c22cc5461a17.pdf) — 현행 RSP.
- [Updating our Preparedness Framework (OpenAI)](https://openai.com/index/updating-our-preparedness-framework/) — High/Critical.
- [Strengthening our Frontier Safety Framework (Google DeepMind)](https://deepmind.google/discover/blog/strengthening-our-frontier-safety-framework/) — CCL.
