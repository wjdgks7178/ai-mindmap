# 카드 YAML 메타데이터

> 모델·데이터셋 카드의 `README.md` 맨 위에는 `---`로 감싼 **YAML 블록**이 있다. 사람이 읽는 본문과 달리 **기계가 읽는 필드**(라이선스·언어·태그·기반 모델 등)여서, Hub가 검색·필터·표시에 쓰고 CI가 검사할 수 있다.

## 쉽게 말하면
책의 표지 뒷면에 붙은 "도서 정보 카드"(제목·저자·분류번호)와 같다. 본문(줄글)은 사람이 읽고, 정보 카드는 도서관 시스템이 읽어 분류·검색에 쓴다. 카드가 비어 있으면 책은 있어도 찾을 수 없다.

## 자세히
(Hugging Face Hub 문서 "Model Cards"를 직접 읽었다. 필드 목록은 문서 기준이며 Hub 기능에 따라 늘어난다.)
- **구조**: 모델 저장소의 `README.md`가 모델 카드로 렌더링되며, 맨 위 YAML에 메타데이터를 둔다. YAML이 없으면 파일 맨 위에 `---`를 쓰고 필드를 적은 뒤 `---`로 닫는다. 편집 방법은 ① 웹의 메타데이터 UI(일부 필드만 지원) ② YAML 직접 편집 ③ `huggingface_hub` 라이브러리다.
- **주요 필드(문서)**
  - `language`, `license`(`other`이면 `license_name`·`license_link`), `tags`
  - `library_name`: 라이브러리 지정(문서는 명시를 권장. 2024년 8월 이후 만든 저장소는 `config.json`만 있다고 transformers로 간주하지 않으므로 `library_name: transformers`를 써야 한다)
  - `base_model`: 미세조정·어댑터·양자화·병합의 원본 모델(목록 가능). 관계는 `base_model_relation`(adapter, merge, quantized, finetune)으로 추론되며 직접 지정할 수 있다.
  - `datasets`: 학습 데이터셋(Hub 식별자). 모델 페이지에 표시되고 필터에 쓰인다.
  - `pipeline_tag`: 과제 유형. 위젯과 API 선택, 필터에 쓰인다.
  - `new_version`: 최신 버전 링크. `model-index`: 구조화된 평가 결과.
- **Hub에서 하는 일(문서)**: 모델 필터링, 라이선스 표시, 데이터셋 링크, 기반 모델 필터 등. 메타데이터는 **발견 가능성(discoverability)** 과 재현성을 돕는다.
- **점검 관점(해석)**: 필드 값이 허용된 형식인지는 [메타데이터 스키마 검증](#metadata-schema-validation)이, 필수 칸이 비었는지는 [카드 필수 칸 점검](#card-field-lint)이 맡는다. Hub의 UI는 일부 필드를 자동완성·검증한다.
- **변하는 부분**: 문서에는 평가 결과를 위한 **새로운 간단 형식**이 별도로 안내되어 있다(상세는 문서의 eval-results 페이지; 이 글은 읽지 않았다).

## 그림으로 보기
```mermaid
flowchart TD
  R["README.md"] --> Y["YAML 블록<br/>기계가 읽음"]
  R --> T["본문<br/>사람이 읽음"]
  Y --> H["Hub: 필터·라이선스 표시·링크"]
  Y --> C["CI: 필드 검사"]
```
```mermaid
flowchart LR
  B["base_model"] --> F["finetune"]
  B --> A["adapter"]
  B --> Q["quantized"]
  B --> M["merge"]
```

## 예시
```yaml
---
license: apache-2.0
language: [ko, en]
library_name: transformers
base_model: HuggingFaceH4/zephyr-7b-beta
datasets: [stanfordnlp/imdb]
tags: [text-classification]
---
```
- 교육 소재: 같은 모델 카드에서 YAML만 지우고 Hub 검색에 걸리는지 비교해 본다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| YAML 메타데이터 | 기계가 읽는 필드 |
| 카드 본문 | 사람이 읽는 서술(용도·한계·편향) |
| [카드 필수 칸 점검](#card-field-lint) | 비었는지 검사 |
| [메타데이터 스키마 검증](#metadata-schema-validation) | 값의 형식·허용 값 검사 |

## 더 읽을거리
- [Model Cards — Hugging Face Hub 문서](https://huggingface.co/docs/hub/model-cards) — 메타데이터 필드 설명(직접 읽음)
