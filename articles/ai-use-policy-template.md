# 사내 AI 사용 정책 틀

> 조직이 직원의 AI 활용 규칙을 정리한 **한 장짜리 문서의 골격**. AI Fluency의 Diligence 세 역량(제작·투명성·배포)을 정책 항목으로 옮길 수 있다.

## 쉽게 말하면
회사 보안 규정집의 AI 편이다. "무엇을 입력해도 되나, 결과를 어떻게 확인하나, 어떻게 알리나"를 직원이 헷갈리지 않게 정해 둔다.

## 자세히
(법적 효력이 있는 양식이 아니라 교육용 구조 제안이다. 정의의 근거는 Anthropic AI Fluency 치트시트와 EU AI Act 해설.)
1. **목적·범위**: 적용 대상(직원·계약자), 대상 AI(승인 도구, 개인 계정 사용 여부).
2. **제작 책임 항목**: 승인된 도구 목록, 입력 금지 정보(개인정보·기밀·고객 데이터), 데이터 보관·학습 사용 설정. ([제작 책임](#creation-diligence))
3. **투명성 항목**: 언제 AI 사용을 알려야 하는가(대외 문서, 고객 접점 챗봇, 생성 이미지·영상). EU AI Act 제50조 같은 법적 의무 확인. ([투명성 책임](#transparency-diligence))
4. **배포 책임 항목**: 검증 책임자, 사실·출처 확인 절차, 승인 레벨(대외 공개물은 상급자 승인). ([배포 책임](#deployment-diligence))
5. **금지·고위험 용도**: 직장 내 감정 인식 등 금지 관행 확인([용도 기반 분류](#use-case-based-classification)).
6. **교육·기록**: 역할별 교육([역할별 교육](#role-based-ai-training)), 교육 기록.
7. **문의·보고 창구**, 정책 검토 주기.
- 주의: 법무·보안 부서 검토를 거쳐야 한다.

## 그림으로 보기
```mermaid
flowchart TD
  P["사내 AI 사용 정책"] --> A["제작: 도구·입력 규칙"]
  P --> B["투명성: 알릴 때"]
  P --> C["배포: 검증·승인"]
  P --> D["금지·고위험"]
  P --> E["교육·기록"]
```
```mermaid
flowchart LR
  I["AI 인벤토리"] --> P2["정책 적용 범위 확정"]
```

## 예시
- 한 장 요약: "승인된 도구만, 고객 개인정보는 입력 금지, 대외 문서는 AI 사용 사실 표기, 숫자·인용은 반드시 원자료 대조."
- 교육 설계 시 정책 한 장을 실습 사례(O/X 퀴즈)로 바꿔 직원이 체험하게 한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 사용 정책 | 조직 차원 규칙 |
| [Diligence Statement](#diligence-statement) | 작업물 단위 선언 |
| 윤리 가이드라인 | 가치·원칙 중심 |
| [AI 인벤토리](#ai-inventory) | 정책 적용 대상 파악 |

## 더 읽을거리
- [AI Fluency: Key Terminology Cheat Sheet](https://assets.claude.com/4396730ed190e691a3712cf2fd6bfe35509deca2.pdf) — Diligence 세 역량.
- [EU AI Act Article 50](https://artificialintelligenceact.eu/article/50/) — 공개 의무 예.
