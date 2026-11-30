# 모델 레지스트리와 카드 연결

> 모델 저장소(레지스트리)의 **버전 번호·해시**와 모델 카드의 **버전 표기·변경 이력**을 서로 가리키게 묶는 운영 방식이다. 그래야 "이 카드의 평가 결과가 어느 모델 파일에 대한 것인가"와 "배포 중인 모델의 카드는 무엇인가"에 바로 답할 수 있다.

## 쉽게 말하면
약병에는 제조 번호(로트)가 찍혀 있고, 설명서에는 "이 로트에 적용"이라고 적혀 있어야 한다. 약이 바뀌었는데 설명서가 옛 로트용이면 사고가 난다. 모델도 파일(버전)과 설명서(카드)를 같은 번호로 묶어 둔다.

## 자세히
두 공식 문서를 직접 읽었다: Hugging Face Hub 모델 카드 문서, MLflow Model Registry 문서.
- **Hugging Face Hub**
  - 모델 카드는 모델 저장소의 `README.md` 파일이며 맨 위 YAML 메타데이터에 `license`, `datasets`, `base_model`, `library_name` 등을 적는다. 평가 결과는 `model-index` 형식으로 쓰고 `source`(예: Open LLM Leaderboard)를 달 수 있다.
  - `base_model`은 파인튜닝·어댑터·양자화·병합 관계(`base_model_relation`)를 나타낸다.
  - 새 버전이 나오면 `new_version: org/모델-v4`로 가리키고, 그 모델도 `new_version`이 있으면 최신까지 이어서 표시한다.
  - (일반 지식, 이 문서에서 확인 안 함) Hub 저장소는 git 기반이라 `README.md`와 모델 파일이 같은 커밋 이력을 공유한다. 커밋 해시로 특정 시점의 카드와 가중치를 함께 고정할 수 있다.
- **MLflow Model Registry**
  - 등록 모델(registered model) 아래에 **모델 버전**(1부터 증가)이 쌓이고, `models:/<이름>/<버전>` URI로 특정 버전을 가리킨다.
  - **별칭(alias)**: `models:/MyModel@champion`처럼 움직이는 이름이 한 버전을 가리킨다. 서비스가 이 별칭을 참조하면 카드·검증 후 별칭만 옮겨 배포 버전을 바꿀 수 있다.
  - **태그**(검증 상태 등 키-값), **설명(마크다운)** 을 모델과 버전별로 달 수 있고, 각 버전은 만든 **run·노트북에 연결**되어 학습 데이터·파라미터를 추적한다.
  - 이 문서는 "모델 카드"라는 이름이나 템플릿을 말하지 않는다. 버전별 설명·태그·계보가 카드 역할을 할 수 있다는 것은 이 지도의 해석이다.
- **연결 규칙(제안)**
  1. 카드 상단에 모델 ID·버전·날짜·파일 해시(또는 Hub 커밋 SHA).
  2. 레지스트리의 버전 설명에 카드 위치(URL)와 카드 버전을 적는다.
  3. 새 버전 등록 시 카드와 평가 결과를 새 버전 기준으로 갱신하고 변경 로그를 남긴다([카드와 버전 관리](#card-versioning)).
  4. 배포는 별칭이 가리키는 버전의 카드가 승인된 뒤에만 옮긴다.
  5. 버그 보고에는 버전(해시)을 붙여 해당 카드·평가와 대조한다.

## 그림으로 보기
```mermaid
flowchart LR
  R["레지스트리: 모델 v3 + 해시"] --> C["카드 v3: 평가·한계·변경 로그"]
  C --> A["별칭 champion → v3"]
  A --> S["서비스가 별칭 참조"]
```
```mermaid
sequenceDiagram
  participant T as 학습
  participant G as 레지스트리
  participant D as 카드
  participant P as 배포
  T->>G: 새 버전 등록(run 연결)
  G->>D: 버전·해시를 카드에 기록
  D->>D: 평가 갱신·변경 로그
  D->>P: 승인 후 별칭 이동
```

## 예시
```yaml
# Hugging Face 카드 메타데이터 예
---
license: apache-2.0
base_model: org/base-7b
new_version: org/my-model-v4   # 이 모델 페이지에 최신 버전 링크 표시
---
```
- MLflow: `models:/fraud-detector@champion`을 서비스가 쓰고, 새 버전 검증이 끝나면 `champion` 별칭을 v4로 옮긴다.
- 교육 활용: 모델 파일명 `v3`과 카드 `v2`가 어긋난 사례를 보고 어디서 틀어졌는지 찾아내는 과제.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| 모델 레지스트리 | 모델 파일의 버전·별칭·계보 관리 |
| 모델 카드 | 모델의 용도·평가·한계 문서 |
| [카드와 버전 관리](#card-versioning) | 카드 자체의 변경 이력 |
| 실험 추적 | 학습 run의 파라미터·지표 기록(레지스트리가 run에 연결) |

## 더 읽을거리
- [Hugging Face Model Cards](https://huggingface.co/docs/hub/model-cards) — 메타데이터·`base_model`·`new_version`(직접 읽음).
- [MLflow Model Registry](https://mlflow.org/docs/latest/ml/model-registry/) — 버전·별칭·태그·계보(직접 읽음).
