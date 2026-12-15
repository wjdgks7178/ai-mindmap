# 기반 모델 계보

> 기반 모델 계보(lineage)는 어떤 모델이 **어느 모델에서 파생됐는지(파인튜닝·어댑터·양자화·병합)**를 따라가는 관계도다. 라이선스·안전·품질 문제가 부모에서 자식으로 따라오기 때문에 도입 검토에서 꼭 확인한다.

## 쉽게 말하면
족보를 떠올리면 된다. 어떤 모델이 "○○ 모델을 개조한 것"이라면 ○○의 사용 조건과 약점이 그대로 물려 내려온다. 겉으로 이름이 다른 모델이라도 뿌리를 알아야 안심하고 쓸 수 있다.

## 자세히
Hugging Face Hub 문서(Model Cards)를 직접 열어 확인했다.
- **`base_model` 필드**: 모델 카드 YAML 메타데이터에 부모 모델의 Hub 식별자를 적는다. 파인튜닝·어댑터(LoRA, PEFT)·양자화 버전, 그리고 병합(merge) 모델을 모두 표시할 수 있다. 병합이면 둘 이상의 부모를 **목록**으로 적는다.
  ```yaml
  base_model: HuggingFaceH4/zephyr-7b-beta
  # 병합
  base_model:
  - Endevor/InfinityRP-v1-7B
  - l3utterfly/mistral-7b-v0.1-layla-v4
  ```
- **관계 종류**: Hub가 현재 모델과 부모의 관계를 `adapter`, `merge`, `quantized`, `finetune` 중에서 추론하며, 필요하면 `base_model_relation: quantized`처럼 직접 지정한다.
- **활용**: 이 정보로 모델 페이지에 부모가 표시되고, 특정 기반 모델에서 파생된 모델을 필터링해 찾을 수 있다.
- **새 버전 링크**: `new_version` 필드로 후속 버전을 가리킨다. 그 모델에도 `new_version`이 있으면 최신 것이 표시된다.
- **라이선스·데이터**: `license`(사용자 정의는 `other` + `license_name`·`license_link`), `datasets` 필드도 같은 메타데이터에 있다.
- **도입 시 의미**: 파생 모델의 실제 사용 조건은 **각 부모의 라이선스·AUP를 모두 만족**해야 하는 경우가 많다([병합 모델 라이선스](#merged-model-license-chain)). 메타데이터는 작성자가 직접 적으므로 틀리거나 비어 있을 수 있어, 모델 카드 본문·저장소 파일로 교차 확인한다(일반 권고).
- 한계: `base_model`이 없는 모델은 계보가 불명확하다. 파일 내용이 부모와 같은지는 메타데이터만으로 증명되지 않는다.

## 그림으로 보기
```mermaid
flowchart TD
  P["기반 모델 A"] --> F["파인튜닝 모델"]
  P --> AD["어댑터 LoRA"]
  P --> Q["양자화 버전"]
  P --> M["병합 모델"]
  P2["기반 모델 B"] --> M
```
```mermaid
flowchart LR
  C["모델 카드 YAML"] --> B["base_model"]
  C --> R["base_model_relation"]
  C --> L["license"]
  B --> T["Hub 모델 트리·필터"]
```

## 예시
- 사내에서 쓰려는 한국어 특화 모델의 카드를 열어 `base_model`이 무엇인지, 그 부모의 라이선스가 상업 이용을 허용하는지 확인한다.
- 카탈로그([모델 카탈로그](#model-catalog-license-column))에 "부모 모델"과 "관계(finetune/merge/quantized)" 열을 추가한다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| finetune | 부모 가중치 전체 또는 일부를 추가 학습 |
| adapter | 부모는 그대로 두고 작은 추가 가중치만 학습 |
| quantized | 부모를 낮은 비트로 압축 |
| merge | 둘 이상의 모델 가중치를 합침 |

## 더 읽을거리
- [Model Cards (Hugging Face Hub 문서)](https://huggingface.co/docs/hub/model-cards) — base_model·license·datasets 메타데이터.
- [Model card metadata 스펙](https://github.com/huggingface/hub-docs/blob/main/modelcard.md?plain=1) — 필드 정의.
