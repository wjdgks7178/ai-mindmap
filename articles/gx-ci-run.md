# CI에서 GX 실행

> 데이터 검증(Great Expectations, GX)을 **코드 저장소의 CI 파이프라인에서 자동으로 돌려**, 검증이 실패하면 빌드·배포를 막는 방식이다. 핵심은 체크포인트 결과의 `success`를 **종료 코드**로 바꿔 주는 것이다.

## 쉽게 말하면
공장 출고 전 검사대를 컨베이어 벨트에 붙여 두는 것이다. 불량이 나오면 벨트가 멈추고(CI 실패), 통과하면 다음 단계로 넘어간다. 사람이 매번 검사 버튼을 누르지 않아도 된다.

## 자세히
(GX 0.18 체크포인트 문서를 직접 읽고, GX 0.18.22를 임시(ephemeral) 컨텍스트로 직접 실행해 결과를 확인했다. CI 설정 파일은 글쓴이의 예시다.)
- **체크포인트(문서)**: `context.add_or_update_checkpoint()`에 이름과 `validations`(각각 `batch_request`와 `expectation_suite_name`의 짝)를 주고 `checkpoint.run()`으로 실행한다. 문서는 반환된 `checkpoint_result`가 "체크포인트 실행에 대한 정보를 담는다"고만 쓰며 **`success` 필드나 파이프라인 실패 처리 방법은 이 페이지에 없다**. 데이터 문서는 `context.build_data_docs()`로 만든다.
- **직접 확인한 결과(0.18.22)**: 결측이 있는 열(`["A","B",None,"C"]`)에 `expect_column_values_to_not_be_null`을 걸고 체크포인트를 실행하자 반환값은 `CheckpointResult`이고 `r.success`가 **`False`**였다. 이를 `0 if r.success else 1`로 바꾸면 **종료 코드 1**이다. 이것이 CI에서 실패를 알리는 가장 단순한 방법이다(공식 문서가 아니라 직접 확인).
- **CI에서의 구성(제안)**: 
  1. 저장소의 `gx/`(또는 `great_expectations/`) 설정과 스위트를 체크아웃한다(`uncommitted/`는 제외).
  2. 의존성(`great_expectations`, DB 드라이버)을 설치한다.
  3. 비밀(접속 문자열)을 **CI의 암호화 변수**로 환경에 주입한다 → [GX config_variables](#gx-config-variables), [비밀을 버전 관리 밖에 두기](#secrets-out-of-version-control).
  4. 체크포인트를 실행하는 스크립트를 돌리고 실패 시 비정상 종료한다.
  5. Data Docs나 결과 JSON을 **아티팩트로 저장**한다([검증 지표 저장소](#validation-metrics-store)로 이어서 쌓기도 함).
- **무엇을 막나**: PR에서 스키마·변환 코드가 바뀌었을 때 검증을 돌려 "필수 열 누락", "허용값 이탈"을 병합 전에 잡는다. 운영 데이터 검증은 CI가 아니라 **스케줄러**(주기 실행)에서 돌리는 경우가 많다.
- **함정**: ① 비밀을 로그에 찍지 않는다 ② CI에서 **운영 DB를 직접 읽는** 검증은 권한·비용에 주의(샘플·스테이징 사용) ③ 느린 검증은 PR마다가 아니라 야간 작업으로 ④ **`mostly` 허용치**가 느슨하면 CI가 통과해도 위반이 있다([mostly 파라미터](#mostly-parameter)) ⑤ 실패 메시지를 읽을 수 있게 결과를 요약해 출력한다.

## 그림으로 보기
```mermaid
flowchart LR
  P["PR 생성"] --> CI["CI 시작"]
  CI --> I["의존성 설치 · 비밀 주입"]
  I --> R["체크포인트 실행"]
  R --> S{"success?"}
  S -->|"False"| X["종료 코드 1 → 빌드 실패"]
  S -->|"True"| OK["다음 단계 · 아티팩트 저장"]
```
```mermaid
flowchart TD
  G["저장소 gx/ 설정"] --> C["체크포인트"]
  U["uncommitted/ (커밋 제외)"] -.->|"CI에서는 환경 변수로 대체"| C
```

## 예시
```python
# ci_validate.py
import sys, great_expectations as gx
ctx = gx.get_context()                 # 저장소의 gx/ 설정 사용
result = ctx.get_checkpoint("daily_checks").run()
sys.exit(0 if result.success else 1)   # 실패하면 비정상 종료 → CI 실패
```
```yaml
# .github/workflows/validate.yml (개념 예시)
- run: pip install great_expectations
- run: python ci_validate.py
  env:
    DB_CONNECTION_STRING: ${{ secrets.DB_CONNECTION_STRING }}
```
- 업무 장면: ETL 코드를 고치는 PR이 올라오면 샘플 데이터에 검증을 돌려 필수 열이 빠지지 않았는지 확인하고, 실패하면 병합을 막는다.

## 헷갈리는 것과 비교
| 개념 | 차이 |
|---|---|
| CI에서 GX 실행 | 코드 변경 때 자동 검증, 실패 시 차단 |
| 스케줄러 검증 | 운영 데이터를 주기적으로 검증 |
| [검증 지표 저장소](#validation-metrics-store) | 결과를 시계열로 쌓아 추세 확인 |
| [GX 설정 폴더](#gx-file-data-context) | CI가 읽는 설정의 위치 |

## 더 읽을거리
- [How to create a new Checkpoint (GX 0.18)](https://docs.greatexpectations.io/docs/0.18/oss/guides/validation/checkpoints/how_to_create_a_new_checkpoint/) — 체크포인트 생성·실행(직접 읽음, 파이프라인 실패 처리는 없음).
