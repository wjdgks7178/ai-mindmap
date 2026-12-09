# PROV 파생 관계 유형

> PROV에서 "엔티티 B는 엔티티 A에서 나왔다"(wasDerivedFrom)를 더 자세히 나누는 세 가지 하위 유형: **개정(Revision)**, **인용(Quotation)**, **1차 출처(PrimarySource)**. 파생이라고 다 같은 파생이 아니기 때문이다.

## 쉽게 말하면
"이 문서는 저 문서에서 나왔다"라고만 하면 모호하다. 그냥 고쳐 쓴 새 판인가(개정), 문장을 따다 붙였나(인용), 현장을 직접 겪은 사람이 만든 원자료인가(1차 출처)에 따라 의미가 다르다. 그래서 이름을 달리 붙인다.

## 자세히
W3C PROV-O 권고안(2026-12 열람, 해당 용어 정의 부분 직접 확인)의 정의다.
- **파생(prov:Derivation / wasDerivedFrom)**: "한 엔티티가 다른 것으로 변환되는 것, 엔티티를 갱신해 새것이 생기는 것."
- **개정(prov:Revision / `prov:wasRevisionOf`)**: 결과 엔티티가 **원본의 수정된 판**인 파생. 문서 v2는 v1의 개정이다.
- **인용(prov:Quotation / `prov:wasQuotedFrom`)**: 텍스트나 이미지 같은 엔티티의 **전부 또는 일부를 그대로 반복**한 것. 보고서의 인용문이 원문의 인용이다.
- **1차 출처(prov:PrimarySource / `prov:hadPrimarySource`)**: 주제에 대해 **직접 경험과 지식을 가진 에이전트가 만든** 것. 현장 측정 데이터나 목격자 기록이 해당한다.
- **관련 관계**: `prov:specializationOf`는 "다른 엔티티의 모든 측면을 공유하는 엔티티"(더 특수한 것)로 예컨대 "모델 v3 배포 2026-12-01 스냅샷"은 "모델 v3"의 특수화일 수 있다(예시는 이 노드의 해석). `prov:alternateOf`는 그 상위 속성이며 이번에 정의 부분은 열람하지 못했다.
- **한정 구조**: `Revision`·`Quotation`·`PrimarySource`는 `prov:Derivation`의 하위 클래스로, 파생 관계를 클래스로 한정(qualified)해 시간·생성 활동 같은 세부를 덧붙일 때 쓴다.
- **AI 데이터에 적용(일반 해석)**: ① 학습 데이터 v2는 v1의 **개정**(정정·추가) ② 요약문이나 프롬프트 예시에 원문을 그대로 옮긴 부분은 **인용** ③ 직접 수집한 설문·센서 데이터는 **1차 출처**, 다른 사람이 정리한 데이터는 2차 출처. 이 구분이 신뢰성 평가([데이터 진정성](#data-authenticity))와 라이선스 확인에 도움이 된다.
- **한계**: 현실에서는 한 파생이 개정이면서 인용일 수 있고, 어느 유형으로 적을지는 작성자의 판단이다.

## 그림으로 보기
```mermaid
flowchart TD
D["wasDerivedFrom 파생"] --> R["Revision: 수정된 판"]
D --> Q["Quotation: 일부·전부 반복"]
D --> P["PrimarySource: 직접 경험한 출처"]
```

## 예시
- 학습 코퍼스: `corpus_v2 wasRevisionOf corpus_v1`(오류 정정), `faq_answer wasQuotedFrom policy_doc`(정책 문서 문장 그대로 인용), `survey_2026 hadPrimarySource field_interviews`(현장 인터뷰에서 직접 수집).

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 개정 | 같은 것의 새 판 |
| 인용 | 일부·전부를 그대로 가져옴 |
| 1차 출처 | 직접 경험한 주체가 만든 원자료 |
| 특수화(specialization) | 같은 것의 더 구체적 한정(파생과 다른 관계) |

## 더 읽을거리
- [W3C: PROV-O](https://www.w3.org/TR/prov-o/) — Derivation, Revision, Quotation, PrimarySource 정의
- [W3C: PROV Primer](https://www.w3.org/TR/prov-primer/) — wasDerivedFrom의 기본 개념
