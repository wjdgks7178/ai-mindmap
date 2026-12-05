# 임시 설정을 파일로 옮기기

> ephemeral(메모리) 컨텍스트에서 시험해 만든 데이터 소스·기대치·체크포인트를 **`convert_to_file_context()`로 한 번에 `gx/` 폴더에 저장**하면 같은 규칙을 다음 실행에서 다시 쓸 수 있다. 직접 파일 컨텍스트에 다시 정의하는 방법도 있다.

## 쉽게 말하면
임시 메모장에 적어 둔 검수 규칙이 마음에 들면, 메모장째 *노트로 옮겨 적는 복사기*(convert) 버튼이 있다. 복사하면 노트(`gx/` 폴더)에 규칙이 남고, 다음 날에도 그 노트를 열면 같은 규칙이 있다.

## 자세히
(출처: great_expectations 1.25.0을 이 세션에서 설치해 직접 실행해 확인, 2026-12-05. 공식 문서는 열어 대조하지 않았다.)
- **방법 1 — 변환(실행)**: ephemeral 컨텍스트에 `p` 데이터 소스, `s` 기대치 묶음, `v` 검증 정의, `cp` 체크포인트를 만든 뒤 `eph.convert_to_file_context()`를 호출하면 `Successfully migrated to FileDataContext!` 메시지와 함께 `FileDataContext`가 반환됐다. 
  - 현재 작업 폴더 아래에 `gx/`가 생기고 `gx/checkpoints/cp.json`, `gx/expectations/s.json`이 만들어졌다.
  - `gx.get_context(mode="file", project_root_dir=".")`로 새로 열었을 때 체크포인트 `cp`와 데이터 소스 `p`가 그대로 있었고, 체크포인트를 실행하면 `success True`였다.
  - `convert_to_file_context()`는 **`project_root_dir` 인자를 받지 않았다**(`TypeError: unexpected keyword argument`). 서명은 인자 없음 `()`이며 현재 작업 폴더에 저장한다.
- **방법 2 — 직접 재정의(실행)**: file 컨텍스트에서 같은 코드를 다시 실행(`add_pandas`, `suites.add`, `validation_definitions.add`, `checkpoints.add`)하면 같은 파일 구성이 만들어졌다. 변환 메서드를 쓰기 어렵거나 내용을 정리해 옮기고 싶을 때 쓴다(제안).
- **파일 구성(실행)**: `gx/checkpoints/cp.json`(내용은 이름, `result_format: SUMMARY`, 검증 정의의 이름과 id), `gx/expectations/s.json`, `gx/validation_definitions/v.json`. 저장된 JSON은 사람이 읽을 수 있어 [버전 관리](#gx-file-data-context)에 올리기 좋다.
- **주의(실행으로 확인한 함정)**: `gx.get_context()`는 *현재 폴더나 상위 폴더에 `gx/`가 있으면* 그것을 찾아 `FileDataContext`를 돌려줬다(상위에 `gx/`가 있는 하위 폴더에서 `FileDataContext`, 깨끗한 폴더에서 `EphemeralDataContext`). 임시로 시험할 때는 `mode="ephemeral"`을 *명시*해야 의도치 않게 파일 컨텍스트에 쓰는 사고를 피한다. 같은 위치에서 `mode="ephemeral"`은 항상 `EphemeralDataContext`였다.
- **결과 이력**: 변환 후 체크포인트를 실행하자 `gx/uncommitted/` 아래에 `config_variables.yml`과 `data_docs/` 등이 생겼다. 검증 결과의 보관은 [GX 검증 결과의 보존](#gx-results-persistence)을 참고.

## 그림으로 보기
```mermaid
flowchart LR
  E["ephemeral: 시험·조정"] --> C["convert_to_file_context()"]
  C --> F["gx/ 폴더: checkpoints·expectations·validation_definitions"]
  F --> R["다음 실행: get_context(mode='file')로 재사용"]
```
```mermaid
flowchart TD
  G["gx.get_context()"] --> Q{"현재·상위 폴더에 gx/ 있음?"}
  Q -->|"예"| FC["FileDataContext (주의!)"]
  Q -->|"아니오"| EC["EphemeralDataContext"]
  M["mode='ephemeral' 명시"] --> EC
```

## 예시
```python
import great_expectations as gx
eph = gx.get_context(mode="ephemeral")      # 임시 시험은 모드를 명시
# ... data_sources / suites / validation_definitions / checkpoints 추가 ...
fctx = eph.convert_to_file_context()        # 현재 폴더에 gx/ 저장
ctx  = gx.get_context(mode="file", project_root_dir=".")   # 다음 실행에서 재사용
```

## 헷갈리는 것과 비교
| 방법 | 장점 | 주의 |
|---|---|---|
| `convert_to_file_context()` | 한 번에 이전 | 저장 위치는 현재 폴더 고정 |
| 파일 컨텍스트에서 다시 정의 | 내용을 정리해 옮김 | 코드를 두 번 관리 |
| [컨텍스트 모드](#gx-context-modes) | 모드 선택 기준 | 기본 `get_context()`의 폴더 탐색 |

## 더 읽을거리
- 이번 글은 외부 문서를 열지 않고 great_expectations 1.25.0을 직접 실행한 결과로 작성했다. 공식 문서의 Data Context 이전 안내와 대조해 버전별 차이를 확인하길 권한다.
