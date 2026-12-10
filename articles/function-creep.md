# 기능 이탈(function creep)

> 정해진 목적으로 모은 데이터나 시스템이, 공식 결정 없이 조금씩 다른 용도로 확장되는 현상. 영국 ICO는 "목적을 처음부터 명시하면 function creep을 피할 수 있다"고 안내한다.

## 쉽게 말하면
출입 확인용으로 단 지문 인식기가 어느새 근태 평가, 이동 동선 감시에도 쓰이는 식이다. 한 번에 크게 바뀌지 않고 "이왕 있는 거 이것도"가 쌓여 처음 약속과 멀어진다.

## 자세히
(ICO 안내와 Article 29 작업반 2013 의견을 검색 결과로 확인. 원문 전체를 읽지는 않았다.)
- GDPR 5조 1항 (b) **목적 제한**은 이를 막는 원칙이다. Article 29 작업반은 같은 개념을 "mission creep"이라 부르며, 목적 제한이 이를 억제한다고 설명한다.
- ICO는 처리·문서·개인정보 고지를 **정기적으로 점검**해 목적이 처음 명시한 범위를 넘어 변하지 않았는지 확인하라고 권한다.
- 새 용도가 필요하면 [양립성 5요소](#compatibility-assessment-factors)로 따지거나 새 동의·법적 근거를 얻는다.
- AI에서는 "학습 데이터로도 쓰자", "로그를 성과 평가에 쓰자"처럼 이미 쌓인 데이터를 재활용하려는 압력으로 나타난다.

## 그림으로 보기
```mermaid
flowchart LR
  A["원래 목적: 출입 확인"] --> B["+ 근태 기록"]
  B --> C["+ 성과 평가"]
  C --> D["+ 동선 감시"]
  D --> E["처음 약속과 멀어짐"]
```

## 예시
- 고객센터 통화 녹음(품질 관리용)을 상담원 AI 학습과 감정 분석 평가에 쓰기 시작 → 고지·근거 재점검 필요.
- 교육 소재: 우리 회사에서 수집 목적이 은근히 넓어진 데이터를 찾아 보는 토론.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 기능 이탈 | 점검 없이 용도가 확장되는 "현상" |
| [양립성 판단](#compatibility-assessment-factors) | 확장을 허용할지 가려내는 "절차" |
| [동의 범위](#consent-scope-limit) | 허용된 용도의 경계 |

## 더 읽을거리
- [ICO: Purpose limitation](https://ico.org.uk/for-organisations/guide-to-the-general-data-protection-regulation-gdpr/principles/purpose-limitation/) — function creep 방지 안내.
- [Article 29 WP203](https://cnpd.public.lu/content/dam/cnpd/fr/publications/groupe-art29/wp203_en.pdf) — 목적 제한 의견서(2013).
