# extra_gated_fields

> HF 데이터셋 카드 메타데이터의 **`extra_gated_fields`로 접근 요청 폼에 추가 입력 항목**(text, checkbox, date_picker, country, select)을 만들 수 있다.

## 쉽게 말하면
도서관 열람 신청서에 "소속, 사용 목적, 비영리 동의" 칸을 직접 추가하는 것이다.

## 자세히
(Hugging Face 문서 직접 확인.)
- 키는 필드 이름, 값은 타입이거나 `type`을 가진 객체. 타입: `text`, `checkbox`, `date_picker`, `country`(ISO 3166-1 alpha-2 기반), `select`(`options`).
- 메시지 문구: `extra_gated_prompt`(요청 화면 문구), `extra_gated_heading`, `extra_gated_description`, `extra_gated_button_content`.
```yaml
extra_gated_fields:
  Company: text
  Country: country
  I want to use this dataset for:
    type: select
    options: [Research, Education, {label: Other, value: other}]
  I agree to use this dataset for non-commercial use ONLY: checkbox
```
- 응답은 데이터셋 **Settings** 탭에서 볼 수 있다. HF 프로필 정보를 수집하지 않아도 이 폼으로 연락처를 받을 수 있다.

## 그림으로 보기
```mermaid
flowchart LR
  Y["YAML: extra_gated_fields"] --> F["요청 폼 생성"]
  F --> R["작성자 Settings에서 응답 확인"]
```

## 예시
사용 목적 선택 + 비영리 동의 체크박스를 필수 입력으로.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| extra_gated_fields | 폼 항목 정의 |
| extra_gated_prompt | 안내 문구 |

## 더 읽을거리
- [Hugging Face Hub: Gated datasets](https://huggingface.co/docs/hub/datasets-gated) — 직접 읽음.
