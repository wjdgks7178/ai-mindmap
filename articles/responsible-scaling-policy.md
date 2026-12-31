# 책임 있는 확장 정책 (RSP)

> Anthropic이 공개한 정책. 모델의 위험한 능력이 일정 수준(ASL)에 이르면 그에 맞는 안전·보안 조치를 갖추지 못한 채 더 강한 모델을 학습·배포하지 않겠다는 조건부 약속.

## 쉽게 말하면
고층 건물을 지을 때 "5층까지는 기본 안전 기준, 10층부터는 더 엄격한 기준을 충족해야 다음 층을 올릴 수 있다"고 정해 두는 것과 같습니다. 모델이 강해질수록 조건이 더 까다로워지고, 조건을 못 채우면 올라가지 않습니다.

## 자세히
- **구조**(Anthropic RSP 소개 페이지, 2023): AI 안전 수준(ASL) 체계가 미국 생물안전수준(BSL)을 느슨하게 본떴고, 위험 수준에 맞는 안전·보안·운영 기준을 적용합니다. 상위 수준일수록 더 엄격한 안전성 입증을 요구([ASL 단계](#asl-levels)).
- **핵심 균형**: 안전 절차를 충족하지 못한 채 규모를 키울 수 없고 필요하면 더 강한 모델 학습을 **일시 중단**해야 합니다. 이는 안전 문제를 풀게 하는 유인이 되며, 이전 단계의 가장 강한 모델을 다음 단계의 안전 기능 개발에 활용하게 해 줍니다.
- **거버넌스**: 이사회 승인을 받았고, 변경 시 Long Term Benefit Trust와 협의한 뒤 이사회 승인이 필요합니다. 평가 과정의 무결성을 지키는 절차적 장치를 담고, 정책 입안자·비영리·다른 기업이 참고하도록 전문을 공개했습니다. 저자들은 이것이 현재의 "최선의 추정"이며 빠른 반복과 방향 수정이 필수적일 것이라 밝혔습니다.
- **유사한 문서**: Google DeepMind의 Frontier Safety Framework(2024-05-17)와 OpenAI Preparedness Framework(2025-04-15 개정) 등이 있습니다([AI 연구소 거버넌스 문서](#ai-lab-governance-documents)).
- **주의**: 이 글은 2023년 소개 페이지 기준입니다. 이후 개정 내용은 이번에 확인하지 못했으므로 최신 정책은 공식 문서를 보세요.

## 그림으로 보기
```mermaid
flowchart TD
    M["모델 능력 평가"] --> C{"임계 능력 도달?"}
    C -- "아니오" --> N["현재 수준 안전 조치로 진행"]
    C -- "예" --> S{"상위 ASL 안전 조치 충족?"}
    S -- "예" --> G["학습·배포 진행"]
    S -- "아니오" --> P["더 강한 모델 학습 일시 중단"]
```

```mermaid
flowchart LR
    A["RSP 승인: 이사회"] --> B["변경 시 LTBT 협의"] --> C["공개: 정책 입안자·타사 참고"]
```

## 예시
- 조직 내 AI 정책에 "고위험 업무에 쓰기 전 요건 체크리스트" 단계를 두는 설계의 참고 사례.
- 교육: 기업이 자기 규칙으로 속도를 제어하는 "조건부 약속"의 구조 설명.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| RSP | 능력 임계(ASL)에 따라 안전 조치를 요구하는 Anthropic 정책 |
| Frontier Safety Framework | Google DeepMind의 비슷한 프레임워크(CCL 사용) |
| Preparedness Framework | OpenAI의 비슷한 프레임워크(High/Critical 수준) |
| 법적 규제 | 외부 강제. RSP는 자율 약속 |

## 더 읽을거리
- [Anthropic's Responsible Scaling Policy](https://www.anthropic.com/news/anthropics-responsible-scaling-policy) — 2023 소개(ASL·균형·거버넌스).
- [Frontier Safety Framework (Google DeepMind)](https://deepmind.google/discover/blog/introducing-the-frontier-safety-framework/) — 비교 사례.
