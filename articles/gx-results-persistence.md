# GX 검증 결과의 보존

> Great Expectations의 검증 결과는 컨텍스트 모드에 따라 **메모리에만 있거나(ephemeral), 디스크에 파일로 쌓인다(file).** 결과 이력이 필요하면 file 모드의 `gx/uncommitted/validations/`가 저장 위치이고, ephemeral에서는 직접 내보내야 한다.

## 쉽게 말하면
검수 결과표를 칠판에 적으면(ephemeral) 수업이 끝나 지우면 사라지지만, 공책에 적으면(file) 다음 날에도 볼 수 있다. 어제와 오늘 결과를 비교하고 싶다면 공책이 필요하다.

## 자세히
(출처: great_expectations 1.25.0을 이 세션에서 설치해 직접 실행해 확인, 2026-12-05. 공식 문서는 열어 대조하지 않았다.)
- **실행 설정**: 같은 체크포인트(`ExpectColumnValuesToNotBeNull(column="x")`)를 널이 있는 데이터프레임(`x=[1, None]`)에 실행.
- **ephemeral(실행)**: 결과 `success False`. 같은 컨텍스트의 `validation_results_store`에 1건이 있었다(세션 안에서만 보존). 프로세스가 끝나면 사라진다(메모리 저장이라는 점은 새 컨텍스트가 데이터 소스를 공유하지 않는 앞선 확인에서 추정).
- **file(실행)**: 체크포인트를 2번 실행하자 저장된 결과가 2건이었고, 디스크에 다음 구조로 쌓였다.
  `gx/uncommitted/validations/<기대치 묶음 이름>/__none__/<UTC 타임스탬프>/<데이터소스-asset>.json`
  예: `gx/uncommitted/validations/s/__none__/20261205T034850.043376Z/p-a.json`.
  새로 만든 file 컨텍스트에서도 결과 2건이 보였다.
- **의미**: 
  - file 모드는 **자동으로 이력이 쌓인다**(실행 때마다 폴더가 하나씩 추가).
  - 결과는 `uncommitted/` 아래라 기본적으로 저장소에 올라가지 않는다([uncommitted 폴더](#gx-uncommitted-folder)). 팀에서 이력을 공유하려면 별도 저장소(스토리지, DB)로 내보내는 설계가 필요하다(제안).
  - ephemeral에서 이력이 필요하면 실행 결과 객체를 직접 JSON으로 저장하거나 [Action](#gx-checkpoint-actions)으로 내보낸다(제안, 이 세션에서 구현은 확인하지 않음).
- **활용(제안)**: 타임스탬프 폴더를 읽어 날짜별 통과율 추이를 만들면 데이터 품질 추세를 볼 수 있다. 결과 파일이 늘어나므로 보존 기간과 정리 규칙을 정한다.

## 그림으로 보기
```mermaid
flowchart TD
  R["체크포인트 실행"] --> M{"컨텍스트 모드"}
  M -->|"ephemeral"| MEM["메모리 store: 세션 종료 시 소멸"]
  M -->|"file"| DISK["gx/uncommitted/validations/<suite>/__none__/<타임스탬프>/*.json"]
  DISK --> H["이력: 새 컨텍스트에서도 조회"]
```
```mermaid
flowchart LR
  F["file 결과 폴더"] --> T["날짜별 통과율 집계"]
  T --> Q["품질 추세 그래프"]
```

## 예시
```python
import great_expectations as gx
ctx = gx.get_context(mode="file", project_root_dir=".")
for _ in range(2):
    ctx.checkpoints.get("cp").run(batch_parameters={"dataframe": df})
print(len(ctx.validation_results_store.list_keys()))   # 2
# 디스크: gx/uncommitted/validations/s/__none__/<타임스탬프>/p-a.json
```

## 헷갈리는 것과 비교
| 항목 | ephemeral | file |
|---|---|---|
| 결과 저장 | 메모리(세션 동안) | 디스크(자동 누적) |
| 새 컨텍스트에서 조회 | 불가 | 가능 |
| 저장소에 올라가나 | 해당 없음 | `uncommitted/`라 기본 제외 |
| [컨텍스트 모드](#gx-context-modes) | 모드 선택 기준 | |

## 더 읽을거리
- 이번 글은 외부 문서를 열지 않고 great_expectations 1.25.0을 직접 실행한 결과로 작성했다. 공식 문서의 Validation Results Store 절과 대조해 버전별 차이를 확인하길 권한다.
