# 메타데이터 스키마 검증

> 스키마 검증은 카드 YAML의 **필드가 있는지뿐 아니라 값의 형식과 허용 값이 맞는지**까지 기계로 확인하는 것이다. Hugging Face Hub는 README.md를 git push할 때 속성을 검증한다고 명시한다.

## 쉽게 말하면
신청서의 "생년월일" 칸에 "내일 쯤"이라고 적으면 칸은 채웠지만 쓸모가 없다. 입력창이 "8자리 숫자만 허용"하면 접수 단계에서 걸러진다. 스키마 검증은 이 입력창 규칙을 카드에 적용하는 것이다.

## 자세히
(Hugging Face `hub-docs`의 모델 카드 메타데이터 명세(modelcard.md)를 직접 읽었다. 명세는 필드 타입을 명시하지 않아 아래 형식은 예시에서 추정했다.)
- **검증 시점(명세)**: "속성은 README.md 변경을 git push할 때 Hub가 검증한다." 잘못된 값이면 push가 거부될 수 있다(거부 방식의 세부는 명세에 없다).
- **필드별 규칙(명세)**
  - `license`: Hub의 라이선스 식별자 목록에 있는 값(예: `apache-2.0`). `other`이면 `license_name`이 필수이고 `license_link`(저장소 안 파일명 또는 URL)를 쓴다.
  - `language`: 언어 코드 목록. `datasets`·`metrics`: Hub의 ID 목록. `tags`: 문자열 목록.
  - `base_model`: 문자열 또는(병합이면) 목록. `library_name`: huggingface.js 모델 라이브러리 목록에 있는 값.
  - `model-index.results[]`: `task.type`(필수), `dataset.type`·`dataset.name`(필수), `metrics[].type`·`value`(필수), `source`가 있으면 `url` 필수.
- **우리 쪽 CI에서 하는 것(일반 원칙)**: Hub에 올리기 전에 같은 검사를 로컬에서 미리 한다. ① YAML 문법 파싱 ② 필수 키 존재 ③ 값이 허용 목록에 있는지(예: 라이선스 ID) ④ 조건부 필수(`other`이면 `license_name`). 사내 카드라면 조직 고유 규칙(담당자 이메일 형식, 갱신일 ISO 날짜 등)을 JSON Schema로 정의해 검사하는 방식이 흔하다(일반 지식).
- **한계**: 형식이 맞아도 **내용이 사실인지**는 알 수 없다. 라이선스를 잘못 골라도 형식은 통과한다. 사람의 [분기 감사](#card-quarterly-audit)가 필요하다.

## 그림으로 보기
```mermaid
flowchart LR
  E["카드 편집"] --> P["YAML 파싱"]
  P --> R["필수 키 확인"]
  R --> V["값 형식·허용 값 확인"]
  V --> OK["통과: 병합·push"]
  V --> NG["실패: 사유 출력"]
```
```mermaid
flowchart TD
  L["license 값"] --> O{"other?"}
  O -- 예 --> N["license_name 필수<br/>license_link 사용"]
  O -- 아니오 --> I["Hub 식별자 목록에 있어야 함"]
```

## 예시
```python
import yaml
meta = yaml.safe_load(front_matter)
assert "license" in meta
if meta["license"] == "other":
    assert "license_name" in meta
```
- 교육 소재: 일부러 `license: Apache2`(식별자 아님)로 적고 어떤 검사가 걸러야 하는지 토론한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| [필수 칸 점검](#card-field-lint) | 비었는지 |
| 스키마 검증 | 형식·허용 값·조건부 필수 |
| [자리표시자 탐지](#placeholder-text-detection) | TODO 같은 채우다 만 칸 |
| [카드 YAML 메타데이터](#card-yaml-front-matter) | 검증 대상 블록 자체 |

## 더 읽을거리
- [Model card metadata spec — hub-docs](https://github.com/huggingface/hub-docs/blob/main/modelcard.md?plain=1) — 필드 규칙·검증 문구(직접 읽음)
- [Model Cards — Hugging Face Hub](https://huggingface.co/docs/hub/model-cards) — 메타데이터 개요(직접 읽음)
