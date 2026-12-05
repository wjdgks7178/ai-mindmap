# GX 컨텍스트 모드 선택

> Great Expectations의 `get_context()`는 설정·결과를 어디에 두느냐에 따라 **ephemeral(메모리), file(폴더에 저장), cloud** 모드를 고른다. 실험·테스트는 ephemeral, 반복 운영은 file이 기본 선택이다. (1.25.0 기준으로 cloud는 종료 안내가 나온다.)

## 쉽게 말하면
임시 메모장(ephemeral)은 쓰고 닫으면 사라지고, 노트(file)는 책장에 꽂혀 다음 날에도 있다. 연습할 땐 메모장이면 충분하지만, 매일 돌리는 검증 규칙은 노트에 적어 둬야 한다.

## 자세히
(출처: great_expectations 1.25.0을 이 세션에서 설치해 모드별로 직접 실행해 확인, 2026-12-05. 모드 이름의 공식 설명 문서는 열어 대조하지 않았다.)
- **기본값(실행)**: `gx.get_context()` → `EphemeralDataContext`. `mode="ephemeral"`도 같은 클래스.
- **file 모드(실행)**: `gx.get_context(mode="file", project_root_dir=".")` → `FileDataContext`. 현재 폴더에 `gx/` 디렉터리가 만들어졌고 내용은 `.gitignore, checkpoints, expectations, great_expectations.yml, plugins, uncommitted, validation_definitions`.
- **저장 차이(실행)**: 
  - ephemeral에서 `data_sources.add_pandas("p1")`을 한 컨텍스트에 추가한 뒤 **다른** ephemeral 컨텍스트에서 보니 `False`(공유되지 않음).
  - file 모드에서 `p_file`을 추가하고 *새로 만든* file 컨텍스트에서 보니 `True`(디스크에서 다시 읽힘).
- **cloud 모드(실행)**: `gx.get_context(mode="cloud")` → `GreatExpectationsError: GX Cloud has been shut down, so this no longer functions and will be removed in great_expectations 2.0.` 즉 이 버전에서는 사실상 사용할 수 없다(실행 메시지 그대로). 클라우드 관련 오래된 예제·글은 현재 동작하지 않을 수 있다.
- **선택 기준(제안)**: 

| 용도 | 모드 | 이유 |
|---|---|---|
| 노트북 실험, 단위 테스트, CI 일회용 검사 | ephemeral | 흔적이 남지 않고 가벼움 |
| 기대치·체크포인트를 저장소에서 버전 관리, 반복 운영 | file | 규칙이 파일로 저장 |
| 팀 공유 UI·관리형 서비스 | (1.25.0에서는 불가) | 종료 안내 |

- **주의**: file 모드의 `uncommitted/` 폴더에는 결과·비밀 정보가 쌓일 수 있어 저장소에 올리지 않도록 `.gitignore`가 만들어진다(실행 시 `gx/.gitignore` 생성 확인, 내용은 열어 보지 않음). 자세한 내용은 [uncommitted 폴더](#gx-uncommitted-folder) 글을 보라.

## 그림으로 보기
```mermaid
flowchart TD
  U["목적"] --> Q{"규칙·결과를 남겨야 하나?"}
  Q -->|"아니오 (실험·테스트)"| E["ephemeral: 메모리"]
  Q -->|"예 (반복 운영)"| F["file: gx/ 폴더"]
  F --> G["저장소에 규칙 커밋, uncommitted는 제외"]
```
```mermaid
flowchart LR
  E1["ephemeral 컨텍스트 A"] -.->|"공유 안 됨"| E2["ephemeral 컨텍스트 B"]
  F1["file 컨텍스트"] -->|"디스크 저장"| F2["새 file 컨텍스트에서 재로드"]
```

## 예시
```python
import great_expectations as gx
ctx = gx.get_context()                                   # ephemeral
ctx = gx.get_context(mode="file", project_root_dir=".")  # gx/ 폴더 생성, 이후 재사용
```

## 헷갈리는 것과 비교
| 모드 | 저장 위치 | 재시작 후 |
|---|---|---|
| ephemeral | 메모리 | 사라짐 |
| file | `gx/` 폴더 | 유지 |
| cloud | (종료됨, 1.25.0) | – |
| [ephemeral 컨텍스트](#gx-ephemeral-context) | 개별 개념 글 | |

## 더 읽을거리
- 이번 글은 외부 문서를 열지 않고 great_expectations 1.25.0을 직접 실행한 결과로 작성했다. 공식 문서(docs.greatexpectations.io)의 Data Context 절과 대조해 버전별 차이를 확인하길 권한다.
