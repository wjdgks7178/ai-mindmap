# 범주 도메인 확장

> 정상적으로 새로 등장한 범주 값(예: 새 결제수단)을 **스키마의 허용 값 목록(도메인)에 추가**해 오탐을 없애는 조정.

## 쉽게 말하면
식당 메뉴판에 없는 메뉴가 주문되면 "메뉴판에 없음" 경고가 뜬다. 신메뉴가 정상 출시된 것이라면 메뉴판(도메인)에 추가해야 한다. 오타나 잘못된 값이라면 데이터를 고쳐야 한다.

## 자세히
TFDV *Get started*(열람 2026-12):
- `validate_statistics`가 `payment_type`에 도메인 밖 값이 있으면 `Unexpected string values — Examples contain values missing from the schema: Prcard (<1%)` 같은 이상을 보고한다.
- **기대된 값이면** 스키마를 갱신: `tfdv.get_domain(schema, 'payment_type').value.append('Prcard')`.
- **진짜 데이터 오류면** 학습에 쓰기 전에 **원본 데이터를 고친다**.
- **판단 기준(제안)**: ① 비율(1% 미만 일회성인가) ② 제품 변경 이력과 일치하는가 ③ 철자·대소문자 변형은 아닌가(정규화로 해결) ④ 모델 입력 인코딩이 새 값을 처리할 수 있는가(원-핫 크기 변경 등).
- 확장 시 [스키마 변경 이력](#schema-version-log)에 사유·날짜를 남기고, 모델이 새 값을 학습하지 않은 상태라면 재학습 필요 여부도 확인.

## 그림으로 보기
```mermaid
flowchart TD
  A["이상: 새 값 Prcard"] --> Q{"기대된 값?"}
  Q -->|예| D["도메인에 추가 + 이력 기록"]
  Q -->|아니오| F["데이터 수정"]
```
```mermaid
flowchart LR
  N["새 값"] --> E["모델 인코딩 확인"]
  E --> R["재학습 필요 여부"]
```

## 예시
- 새 결제수단 "간편결제" 출시 → 도메인에 추가, 해당 값이 모델 학습 데이터에 없다면 재학습 일정 잡기.
- 교육 활용: 오타 vs 신규 값 구분 연습.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 도메인 확장 | 허용 값 목록 추가 |
| [존재 비율 완화](#presence-min-fraction) | 채움 비율 기준 조정 |
| 데이터 정제 | 잘못된 값을 고침 |
| 드리프트 | 값 분포의 시간 변화 |

## 더 읽을거리
- [Get started with TFDV](https://www.tensorflow.org/tfx/data_validation/get_started) — 도메인 추가 예.
