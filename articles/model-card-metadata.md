# 모델 카드 메타데이터

> 모델 카드 맨 위에 YAML로 적는 **기계가 읽는 정보**(라이선스·언어·데이터셋·기반 모델 등). 검색·필터·표시에 쓰인다.

## 쉽게 말하면
책의 앞표지·판권 면과 같다. 본문(설명글)을 읽기 전에 제목·저자·분류·라이선스가 있어야 도서관이 책을 정리할 수 있다.

## 자세히
Hugging Face Hub 문서를 확인했다.
- 모델 카드는 레포의 `README.md`이고 맨 위에 `---`로 감싼 YAML 구간이 메타데이터다.
- 주요 필드: `language`, `tags`, `license`(커스텀은 `other` + `license_name`·`license_link`), `datasets`(학습 데이터 허브 ID), `base_model`(파인튜닝·어댑터·양자화·병합의 원본. 관계는 `finetune|adapter|quantized|merge`로 추론되며 `base_model_relation`으로 지정 가능), `new_version`, `pipeline_tag`(작업 종류. 위젯·API 결정), `library_name`, `model-index`(평가 결과 구조화).
- 주의: 2024년 8월 이후 만든 레포는 `config.json`만으로 `transformers`로 간주하지 않으므로 `library_name: transformers`를 명시해야 한다.
- 효과: 허브에서 라이선스·데이터셋·작업별로 **필터** 가능, 라이선스가 모델 페이지에 표시됨.
- 본문(텍스트)에는 모델 설명, 의도한 사용과 한계(편향·윤리), 학습 파라미터, 데이터셋, 평가 결과를 적도록 권한다.

## 그림으로 보기
```mermaid
flowchart TD
  R["README.md"] --> Y["YAML 메타데이터"]
  R --> T["본문 설명"]
  Y --> F["허브 검색·필터"]
  Y --> W["라이선스·위젯 표시"]
```
```mermaid
flowchart LR
  B["base_model: 원본"] --> FT["파인튜닝"]
  B --> AD["어댑터"]
  B --> QZ["양자화"]
```

## 예시
```yaml
---
license: apache-2.0
language: [ko, en]
base_model: some-org/base-7b
datasets: [my-org/my-data]
pipeline_tag: text-generation
library_name: transformers
---
```
- 모델 비교표를 만들 때 이 필드들을 열로 쓰면 라이선스·기반 모델 계보를 빠르게 확인한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 메타데이터 | 기계가 읽는 YAML |
| 본문 | 사람이 읽는 설명 |
| [모델 카드](#model-card) | 둘을 합친 문서 |
| [모델 라이선스](#model-license) | `license` 필드가 가리키는 법적 조건 |

## 더 읽을거리
- [Model Cards (Hugging Face Hub docs)](https://huggingface.co/docs/hub/model-cards) — 필드별 설명.
- [Model Cards for Model Reporting](https://arxiv.org/abs/1810.03993) — 개념 출처.
